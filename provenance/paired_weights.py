from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from datetime import date, datetime, timezone
from fractions import Fraction as F
from hashlib import sha256
from io import BytesIO, StringIO
from itertools import product
from pathlib import Path
from statistics import median
from urllib.request import Request, urlopen
import csv
import json
import re

from bs4 import BeautifulSoup
from pypdf import PdfReader

HERE = Path(__file__).resolve().parent
OUT = HERE.parent
V3 = OUT / "cis-private-benchmark-2026-11-09"
CIS_PDF = "https://www.cis.es/documents/d/guest/3584_estimacion-pdf"
GAD3_PAGE = "https://www.gad3.com/barometro-abc-i-estimacion-de-voto-nacional-noviembre-2026/"
GAD3_CSV = "https://datawrapper.dwcdn.net/YXZE0/6/data.csv"
PARTIES = ("PP", "PSOE", "VOX")


def fetch(url):
    with urlopen(Request(url, headers={"User-Agent": "Mozilla/5.0"}), timeout=24) as response:
        body = response.read(2_000_001)
        assert len(body) <= 2_000_000
        return body, {"url": url, "resolved": response.url,
                      "sha256": sha256(body).hexdigest(), "bytes": len(body),
                      "retrieved": datetime.now(timezone.utc).isoformat()}


def load(path):
    body = path.read_bytes()
    return json.loads(body.decode("utf-8")), sha256(body).hexdigest()


def parse_sources():
    with ThreadPoolExecutor(max_workers=3) as pool:
        (cis, cis_ref), (page, page_ref), (private, private_ref) = pool.map(
            fetch, (CIS_PDF, GAD3_PAGE, GAD3_CSV))
    prior, _ = load(OUT / "cis-3584-admission-2026-11-12" / "CIS3584_RECEIPT.json")
    assert cis_ref["sha256"] == prior["receipts"]["estimate"]["sha256"]
    text = PdfReader(BytesIO(cis)).pages[1].extract_text()
    assert "45.074" in text and "3584" in text
    values = {}
    for party in PARTIES:
        match = re.search(r"(?m)^\s*" + party + r"\s+\d+,\d+\s+±\d+,\d+\s+(\d+,\d+)", text)
        assert match, party
        values[party] = F(match[1].replace(",", "."))
        assert values[party] == F(prior["estimates"][party]["estimate_valid_percent"])
    soup = BeautifulSoup(page, "html.parser")
    clean = " ".join(soup.get_text(" ", strip=True).split())
    assert re.search(r"Del 3 al 5 de noviembre", clean, re.I)
    assert "1.502" in clean and "En coalición con PP" in clean and "YXZE0" in str(soup)
    rows = list(csv.DictReader(StringIO(private.decode("utf-8-sig"))))
    field = next(key for key in rows[0] if key.startswith("% Est."))
    points = {row["Partido"].upper(): F(row[field].replace(",", "."))
              for row in rows if row["Partido"].upper() in PARTIES}
    assert set(points) == set(PARTIES)
    return values, points, {"cis": cis_ref, "private": private_ref, "private_fiche": page_ref,
                            "cis_field": prior["field"], "private_field": ["2026-11-03", "2026-11-05"],
                            "cis_n": prior["interviews"], "private_n": 1502}


def votes(event, poll, party):
    row = event["values"][party]
    cis = (F(row["cis_lower"]) + F(row["cis_upper"])) / 2
    private = poll["values"][party]
    assert private["lower"] == private["upper"]
    return cis, F(str(private["lower"])), F(row["truth"])


def rank(keys, events, polls):
    available = defaultdict(dict)
    for (key, firm), row in polls.items():
        if key in keys:
            available[key][firm] = sum(abs(p-y) for c,p,y in
                                       (votes(events[key], row, party) for party in PARTIES)) / 3
    scales = {key: median(by_firm.values()) for key, by_firm in available.items()}
    firms = set.intersection(*(set(available[key]) for key in keys))
    return sorted((sum(i * available[key][firm] / (scales[key] or 1)
                       for i, key in enumerate(keys, 1)) / sum(range(1, len(keys)+1)), firm)
                  for firm in firms)


def fit_weight(rows):
    numerator = sum((p-c) * (y-c) for c,p,y in rows)
    denominator = sum((p-c)**2 for c,p,y in rows)
    assert denominator > 0
    weight = max(F(0), min(F(1), numerator / denominator))
    objective = lambda w: sum((c+w*(p-c)-y)**2 for c,p,y in rows)
    assert all(objective(weight) <= objective(F(i, 100)) for i in range(101))
    return weight


def train(keys, events, observations, parties=PARTIES):
    return fit_weight([votes(events[key], observations[key], party)
                       for key in keys for party in parties])


def midpoint(start, end):
    return F(date.fromisoformat(start).toordinal()+date.fromisoformat(end).toordinal(), 2)


def forward(keys, events, polls, panel):
    rows = []
    for key in keys:
        target = events[key]
        available = [e for e in keys if events[e]["date"] < target["date"] and
                     events[e]["truth_available"] < target["field_end"]]
        if len(available) < 2:
            continue
        ranking = rank(available, events, polls)
        if len(ranking) < 2:
            continue
        _, firm = ranking[0]
        if (key, firm) not in polls:
            continue
        w = train(available, events, {e: polls[e,firm] for e in available})
        for party in PARTIES:
            c,p,y = votes(target, polls[key,firm], party)
            paired = c + w*(p-c)
            rows.append({"panel": panel, "event": key, "party": party, "history": available,
                         "firm": firm, "private_weight": w, "cis": c, "private": p, "official": y,
                         "paired": paired, "cis_error": c-y, "private_error": p-y,
                         "paired_error": paired-y, "equal_error": (c+p)/2-y,
                         "change_absolute_vs_cis": abs(paired-y)-abs(c-y),
                         "change_absolute_vs_private": abs(paired-y)-abs(p-y)})
    return rows


def block_test(rows):
    per_event = defaultdict(lambda: F(0))
    for row in rows:
        per_event[row["event"]] += row["change_absolute_vs_private"] / 3
    vals = list(per_event.values())
    statistic = abs(sum(vals))
    permutations = [abs(sum(s*x for s,x in zip(sign, vals)))
                    for sign in product((-1,1), repeat=len(vals))]
    return {"event_count": len(vals), "p_two_sided": F(sum(x>=statistic for x in permutations), len(permutations)),
            "requires_symmetry_at_event_level": True}


def write_csv(path, rows):
    with path.open("x", encoding="utf-8", newline="") as output:
        writer = csv.DictWriter(output, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows({key: str(value) if isinstance(value, F) else value
                          for key,value in row.items()} for row in rows)


def main():
    data, history_hash = load(V3 / "ANALYSIS_INPUTS_V3.json")
    primary, _ = load(V3 / "run03" / "RESULTS.json")
    events = data["events"]
    polls = {(row["event"], row["firm"]): row for row in data["selected_polls"]}
    observations, _ = load(V3 / "POLL_OBSERVATIONS.json")
    all_observations = {row["id"]:row for row in observations+data["adjudicated_extra_observations"]}
    panels = {"CONGRESS": [e for e in data["national"] if events[e]["office"] == "CONGRESS"],
              "NATIONAL": data["national"], "RECENT": data["recent"]}
    assert tuple(panels["CONGRESS"]) == ("APR2019", "NOV2019", "GEN2023")
    c, p, sources = parse_sources()
    private_gaps = {party:p[party]-c[party] for party in PARTIES}
    historic, checks, fit, forward_rows = [], {}, {}, []
    for name, keys in panels.items():
        ranking = rank(keys, events, polls)
        score, winner = ranking[0]
        firm = "GAD3"
        if name != "CONGRESS":
            assert winner == primary["panels"][name]["winner"] == firm
            assert abs(score-F(primary["panels"][name]["ranking"][0]["score"])) < F(1,10**10)
        selected = {key: polls[key,firm] for key in keys}
        closest = {item["event"]:all_observations[item["poll_id"]]
                   for item in data["closest_field_pairs"] if item["firm"] == firm and item["event"] in keys}
        weight = train(keys, events, selected)
        fit[name] = {"events": keys, "firm": firm, "ranking_winner": winner,
                     "ranking": ranking, "weight": weight,
                     "weight_by_party": {party:train(keys,events,selected,(party,)) for party in PARTIES},
                     "omit_one_weight": {key:train([e for e in keys if e!=key],events,selected) for key in keys},
                     "closest_field_weight": train(keys,events,closest)}
        fold_rows = forward(keys, events, polls, name)
        checks[name] = block_test(fold_rows)
        forward_rows.extend(fold_rows)
        for key, poll in selected.items():
            event = events[key]
            days = midpoint(poll["field_start"],poll["field_end"])-midpoint(event["field_start"],event["field_end"])
            for party in PARTIES:
                a,b,y = votes(event,poll,party)
                historic.append({"panel":name, "event":key, "party":party, "study":event["study"],
                                 "cis_field_start":event["field_start"], "cis_field_end":event["field_end"],
                                 "private_field_start":poll["field_start"], "private_field_end":poll["field_end"],
                                 "private_midpoint_minus_cis_days":days,
                                 "official_published":event["truth_available"], "cis":a, "private":b,
                                 "official":y, "cis_error":a-y, "private_error":b-y,
                                 "paired_fit_error":a+weight*(b-a)-y, "private_minus_cis":b-a,
                                 "private_source":" | ".join(poll["reference_urls"])})

    with (OUT/"cis-a-3584-provisional-2026-11-12"/"A_3584_NACIONAL.csv").open(encoding="utf-8") as file:
        a = {row["group"]:F(row["A_3584_pct"]) for row in csv.DictReader(file)}
    a_result = {"PP":a["PP"]+a["UPN_PP"], "PSOE":a["PSOE_PSC"], "VOX":a["VOX"]}
    current = []
    w = fit["CONGRESS"]["weight"]
    for party in PARTIES:
        current.append({"party":party, "cis_3584":c[party], "gad3":p[party], "gad3_minus_cis":private_gaps[party],
                        "paired_congress":c[party]+w*private_gaps[party],
                        "paired_equal":(c[party]+p[party])/2,
                        "paired_national":c[party]+fit["NATIONAL"]["weight"]*private_gaps[party],
                        "paired_recent":c[party]+fit["RECENT"]["weight"]*private_gaps[party],
                        "paired_party_weight":c[party]+fit["CONGRESS"]["weight_by_party"][party]*private_gaps[party],
                        "a_provisional":a_result[party]})
    write_csv(HERE/"INDICADOR_ACTUAL.csv", current)
    write_csv(HERE/"PARES_HISTORICOS.csv", historic)
    write_csv(HERE/"VALIDACION_CRONOLOGICA.csv", forward_rows)
    receipt = {"historical_inputs_sha256":history_hash, "protocol_sha256":sha256((HERE/"PROTOCOLO.md").read_bytes()).hexdigest(),
               "sources":sources, "current_midpoints_apart_days":midpoint(*sources["private_field"])-midpoint(*sources["cis_field"]),
               "fit":fit, "event_sign_flip_vs_private":checks,
               "current":current, "history_rows":len(historic), "forward_rows":len(forward_rows)}
    with (HERE/"RECIBO_INDICADOR.json").open("x", encoding="utf-8") as out:
        json.dump(receipt,out,ensure_ascii=False,indent=2,default=str)
        out.write("\n")
    print({k:(v["ranking_winner"], float(v["weight"]), {p:float(w) for p,w in v["weight_by_party"].items()},
              {e:float(w) for e,w in v["omit_one_weight"].items()},float(v["closest_field_weight"]))
           for k,v in fit.items()})
    for row in current:
        print({key:round(float(value),4) if isinstance(value,F) else value for key,value in row.items()})
    for row in forward_rows:
        print(row["panel"],row["event"],row["party"],row["firm"],*(round(float(row[k]),4) for k in
              ("private_weight","cis_error","private_error","paired_error","equal_error")))


if __name__ == "__main__":
    main()
