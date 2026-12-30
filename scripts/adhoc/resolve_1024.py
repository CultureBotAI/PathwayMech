"""PR 1024, 2026-12-30. Replay scoped corrections from the reviewed Git tree.

Read the pinned YAML and committed evidence. By default only validate a plan.
Use --apply [slug ...] to write changed records after checking the entire plan.
Refuse drift, unrelated field changes, edits to quotations and M5-owned files.
"""

import argparse
import copy
import json
import re
import subprocess
from pathlib import Path

import yaml
from audit_1024 import EXCLUDED

from pathwaymech.schema import validate_record

HEAD = "3026a2e737e4d8278896712f138ff1c1d9706c61"
PREDICTIONS = """
glutathione-biosynthesis gsh-curated-035
adenosine-ribonucleotides-de-novo-biosynthesis amp-curated-003
gentisate-degradation-i gentisate-curated-005 gentisate-curated-006 gentisate-curated-007
l-lyxose-degradation lyxose-029
sedoheptulose-bisphosphate-bypass sbp-056 sbp-058 sbp-059
trans-trans-farnesyl-diphosphate-biosynthesis cofactor-73954f3c0fc0
guanosine-ribonucleotides-de-novo-biosynthesis gmp-curated-008
nad-salvage-pathway-v causal-review-36 causal-review-37
l-tryptophan-biosynthesis edge-038
citrulline-biosynthesis cofactor-9da6898b0c4d cofactor-39cceffa6749
assimilatory-sulfate-reduction cofactor-5c1742e090c6 cofactor-4193d639ed35
gluconeogenesis-i edge-059
periplasmic-nad-degradation edge-011 cofactor-2796f5bbf4d9 cofactor-c9b4e60918e0
l-lysine-biosynthesis-i edge-090
l-ornithine-biosynthesis-i edge-047
s-methyl-5-thio-alpha-d-ribose-1-phosphate-degradation-iii oah-plp
methylglyoxal-catabolism cofactor-3263ffaee847 cofactor-701d2ba34569 cofactor-33012249bd91
methylglyoxal-degradation-iii-escherichia-coli smp0002091-edge-019 smp0002091-edge-020
l-homocysteine-biosynthesis curated-028
oleate-biosynthesis cofactor-896cc10c6831
valine-degradation cofactor-43ef6e61857d
adenosine-deoxyribonucleotides-de-novo-biosynthesis-ii edge-012
amino-sugar-superpathway amino-069
calvin-cycle calvin-edge-106 calvin-edge-107
d-xylose-degradation-i edge-013
pyridoxal-5-phosphate-biosynthesis-i pdxB-regeneration-output-15801 pdxB-regeneration-enables
adenosylcobalamin-biosynthesis-from-adenosylcobinamide-gdp-i nla-edge-017 nla-edge-018 nla-edge-019
threonine-biosynthesis-from-aspartate-escherichia-coli smp0000992-edge-037 smp0000992-edge-038
l-ascorbate-degradation-i ascorbate-038
dolichyl-glucosyl-phosphate-biosynthesis cofactor-ad9ff5447ab5
glutamate-degradation-i cofactor-fcb2daae135a
lipid-iva-biosynthesis cofactor-3a4351d53560
isoprenoid-biosynthesis-nonmevalonate-pathway-escherichia-coli smp0000991-edge-060
desferrioxamine-b-biosynthesis dfoB-edge-049
"""

AMP = "adenosine-ribonucleotides-de-novo-biosynthesis"
SBP = "sedoheptulose-bisphosphate-bypass"
FPP = "trans-trans-farnesyl-diphosphate-biosynthesis"
THI = "thiamine-biosynthesis"
MENA = "superpathway-of-menaquinol-8-biosynthesis-i"
PEA = "phenylethylamine-degradation-ii"
CAT = "catechol-degradation-to-beta-ketoadipate"
EMC = "ethylmalonyl-coa-pathway"
MEP = "methylerythritol-phosphate-pathway-i"
TRE = "mycobacterium-trehalose-biosynthesis"
INS = "inositol-phosphate-biosynthesis"
GMP = "guanosine-ribonucleotides-de-novo-biosynthesis"
EUT = "ethanolamine-utilization"
MG = "methylglyoxal-degradation-iii-escherichia-coli"
FRL = "fructoselysine-and-psicoselysine-degradation-escherichia-coli"
TYR = "l-tyrosine-biosynthesis-i"
HIS = "l-histidine-biosynthesis"
SOD = "superoxide-radicals-degradation"
ARG = "l-arginine-biosynthesis-i"
HOM = "l-homocysteine-biosynthesis"
PCH = "pyochelin-biosynthesis"
SHI = "shikimate-degradation-ii"
PIP = "phosphatidylinositol-phosphate-biosynthesis"
AMINO = "amino-sugar-superpathway"
AAS = "adenine-and-adenosine-salvage-ii"
GAL = "d-galacturonate-degradation-i"
PDX = "pyridoxal-5-phosphate-biosynthesis-i"
ISO = "isoprenoid-biosynthesis-nonmevalonate-pathway-escherichia-coli"
THR = "threonine-biosynthesis-from-aspartate-escherichia-coli"
ASC = "l-ascorbate-degradation-i"
CHI = "chitin-biosynthesis"
PUT = "putrescine-degradation-ii"
SBN = "staphyloferrin-b-biosynthesis"


def by_id(rows):
    return {row["id"]: row for row in rows}


def refs(e, names):
    return [copy.deepcopy(ev) for ev in e["evidence"] if ev["reference_id"] in names.split()]


def qualifier(e):
    return e["endpoint_qualifiers"][0]


def trim(e, stop):
    q = qualifier(e)
    ev = q["evidence"][0]
    assert stop in ev["source_assertion"]
    ev["source_assertion"] = ev["source_assertion"].split(stop)[0].rstrip()


def correct(records):
    def edge(slug, key):
        return by_id(records[slug]["mechanistic_edges"])[key]

    for line in PREDICTIONS.strip().splitlines():
        slug, *keys = line.split()
        for key in keys:
            e = edge(slug, key)
            if e.get("knowledge_level") == "prediction":
                print("Already marked", slug, key)
                continue
            e["knowledge_level"] = "prediction"

    # #1069–1074. Only carry the construct for the matching protein and study.
    for n in (*range(50, 59), 60):
        ev = edge(AMINO, f"amino-{n:03d}")["evidence"][1]
        assert "cross-references native" in ev["source_assertion"]
        assert ev["source_locator"] == "/comments[commentType=SUBUNIT]/texts"
        ev["source_locator"] = edge(AMINO, "amino-059")["evidence"][1]["source_locator"]
    ev = edge(AMINO, "amino-085")["evidence"][0]
    assert ev["reference_id"] == "PMID:33895133"
    ev["source_locator"] = ev["source_locator"].removesuffix("; PMID:22167185 transport context")
    edge(AAS, "aas2-019")["description"] = (
        "The Aspartate Metabolism subpathway contains only the downstream IMP "
        "interface interaction."
    )
    template = edge(PDX, "pdxB-regeneration-enables")
    for key in ("edge-049", "pdxB-bound-nad"):
        e = edge(PDX, key)
        assert e["subject"] == template["subject"] and refs(e, "PMID:20831184")
        q = copy.deepcopy(qualifier(template))
        q["description"] = q["description"].split(" The coupled assay")[0]
        e["endpoint_qualifiers"] = [q]
    e = edge(PDX, "edge-062")
    e["endpoint_qualifiers"] = [
        {
            "endpoint": "subject",
            "kind": "experimental_construct",
            "description": (
                "The reverse assay used a MalE/SerC fusion and factor-Xa-cleaved protein."
            ),
            "evidence": refs(e, "PMID:8706854"),
        }
    ]
    e = edge(GAL, "galacturonate-curated-011")
    q = qualifier(e)
    q["description"] = (
        "The earlier cloning protocol used pET28. The later E. coli UxaC study reports "
        "dipicolinate treatment and a D-glucuronate assay with chelator present."
    )
    q["evidence"].extend(refs(e, "PMID:19678710"))

    # #1076–1082. Bound claims to the reported system and matching source.
    for key in ("isph-his6-flda-fpr-ipp", "isph-his6-flda-fpr-dmapp"):
        e = edge(ISO, key)
        assert e["predicate"] == "catalyzes" and "does not supply" in e["description"]
        e["predicate"] = "enables"
    edge(THR, "smp0000992-edge-031")["description"] = (
        "The ASD assay in desalted K12 Tir8 extract measured the reverse reaction with "
        "D,L-aspartate semialdehyde. Rhea specifies the L reaction. The extract measurement "
        "does not establish purified-protein kinetics."
    )
    for key, stop in (
        ("edge-003", " Assay additives"),
        ("edge-005", "; these engineered"),
        ("edge-027", " Exact 1995"),
    ):
        e = edge(CHI, key)
        trim(e, stop)
        ev = qualifier(e)["evidence"][0]
        ev["source_assertion"] = ev["source_assertion"].rstrip(".") + "."
    for n in (24, 25, 26):
        e = edge(PUT, f"putrescine-edge-{n:03d}")
        q = qualifier(e)
        q["evidence"] = refs(e, q["evidence"][0]["reference_id"])
    for n in (*range(14, 21), 23, 24):
        e = edge(ASC, f"ascorbate-{n:03d}")
        assert {e["subject"], e["object"]} & {"RHEA:28804", "RHEA:14354", "RHEA:22369"}
        e["description"] = e["description"].replace(
            "RHEA:18499 retains the right-to-left orientation of its master equation; this",
            "This material role",
        )
    e = edge(ISO, "smp0000991-edge-033")
    e["description"] = e["description"].replace("direct IspH donor", "direct IspG donor")
    for n in (61, 63, 65, 69, 71):
        e = edge(ISO, f"smp0000991-edge-{n:03d}")
        e["description"] = e["description"].split("; IspE reviewed")[0] + "."
    for n in (51, 52, 54):
        e = edge(SBN, f"sbn-edge-{n:03d}")
        trim(e, "; SbnF is described")
        qualifier(e)["evidence"][0]["source_assertion"] += "."
    for n, gene in ((53, "ulaG"), (54, "ulaA")):
        e = edge(ASC, f"ascorbate-{n:03d}")
        ev = e["evidence"][0]
        ev["source_assertion"] = ev["source_assertion"].replace(
            f"The reviewed reference encodes {gene}",
            f"The reviewed entry identifies the product of {gene}",
        )
        if n == 53:
            assert e["evidence"][-1]["quote"] == "uptake"
            e["evidence"].pop()
            e["description"] = (
                "Expression of ulaG supplies its encoded protein for this step. "
                "The gene mapping does not measure lactonase activity."
            )

    # #1042–1046. Preserve the negative promoter test and the distinct XML digest.
    edge(SBP, "sbp-056")["description"] = (
        "The sign of the RpoS effect on fbaA expression is inferred in the tested strains. "
        "The immediate-promoter test detected no transcription product. Operon-mediated "
        "or indirect effects remain possible."
    )
    receipt = json.loads(
        Path("research/causal_graphs/2026-12-10/sedo-bypass-ecoli-curation.json").read_text()
    )["evidence_format_correction"]["additional_source"]
    assert receipt["reference_id"] == "PMID:21272324"
    by_id(records[SBP]["references"])["PMID:21272324"]["source_version"] = (
        "Europe PMC full-text XML (digest below), including the body, Table 1 and captions. "
        "The original Figure 2 PDF was inspected separately for panel e at 100N "
        f"(SHA-256 {receipt['sha256']}). Other figure pixels remain unassessed."
    )
    for i in range(32, 37):
        e = edge(SBP, f"sbp-{i:03}")
        first = e["description"].split(". ")[0] + "."
        assert e["description"].endswith(first)
        e["description"] = e["description"][: -len(first)].rstrip()
    e = edge(MENA, "menaquinol-edge-047")
    assert e["evidence"][-1]["reference_id"] == "PMID:23564174"
    e["evidence"].pop()
    e["description"] = (
        "PWY-5838 includes PWY-5837, whose reaction layout selects isochorismate synthesis."
    )
    terms = [
        e
        for e in records[THI]["mechanistic_edges"]
        if e["id"].startswith(("snz3-has-", "thiamine-thdp-hydrolysis-"))
    ]
    assert len(terms) == 12
    for e in terms:
        assert e["subject"] in {"RHEA:26406", "RHEA:27999"} and "coefficient" not in e
        e["coefficient"] = 4 if e["id"] == "snz3-has-output-15377" else 1
    by_id(records[TRE]["participants"])["Reactome:R-ALL-868632"]["category"] = "polymer"

    # #1049. Keep curator caveats in descriptions. Reuse separately cited assertions.
    e = edge(THI, "edge-067")
    trim(e, " Candida glabrata")
    qualifier(e)["evidence"][0]["source_locator"] = "Protein preparation and coupled TMP assay"
    e = edge(CAT, "cat-021")
    qualifier(e)["evidence"] = refs(e, "PMID:3214177")
    for i in range(5, 8):
        trim(edge("gentisate-degradation-i", f"gentisate-curated-{i:03}"), " No purified")
    trim(edge(AMP, "edge-004"), " The paper reports")
    for i in (4, 5):
        trim(edge(AMP, f"amp-curated-{i:03}"), " Competition")
    e = edge(AMP, "edge-010")
    qualifier(e)["evidence"] = refs(e, "PMID:15753074 PMID:8537371")
    e = edge(FPP, "edge-008")
    qualifier(e)["evidence"] = refs(e, "PMID:2681212 PMID:2223785 PMID:7908830")
    e = edge(FPP, "edge-001")
    qualifier(e)["description"] = (
        "The EEF-tagged yeast FPPS preparation was assayed with GPP and IPP for the second "
        "condensation. Its kinetic measurements do not quantify this DMAPP and IPP step."
    )
    for key in ("edge-001", "edge-003"):
        trim(edge(FPP, key), " The EEF tag")
    e = edge(FPP, "cofactor-73954f3c0fc0")
    qualifier(e)["description"] = (
        "The EEF-tagged FPPS assay contained 1 mM MgCl2. The magnesium stoichiometry "
        "comes from a separate similarity annotation."
    )
    trim(e, " The EEF tag")
    for ev in e["evidence"]:
        if ev["reference_id"] == "PMID:8159703":
            ev["source_assertion"] = ev["source_assertion"].split(" This is distinct")[0]
        if ev["reference_id"] == "UniProtKB:P08524":
            ev["source_assertion"] = (
                "The reviewed entry transfers a two-magnesium-per-subunit annotation "
                "by similarity from Q12051."
            )
    e = edge(PEA, "phenethylamine-ii-edge-013")
    qualifier(e)["evidence"] = [
        copy.deepcopy(ev)
        for other in records[PEA]["mechanistic_edges"]
        for ev in other["evidence"]
        if ev["reference_id"] == "PMID:18177365"
        and "strain-U Pea route" in ev.get("source_assertion", "")
    ][:1]
    e = edge(PEA, "phenethylamine-ii-edge-014")
    qualifier(e)["evidence"] = refs(e, "NCBIProtein:ABR57205.1 MetaCyc:CPLX-8089")

    # #1050–1051. Restrict descriptions to the specific participant or reaction.
    for i in (95, 97, 98, 99, 101, 102, 103, 104):
        q = qualifier(edge(EMC, f"emc-{i:03}"))
        assert "pET16b" in q["description"] and q["kind"] == "molecular_state"
        q["kind"] = "experimental_construct"
    edge(EMC, "emc-096")["description"] = (
        "UniProtKB Q3J4D7 identifies cobamamide as a cofactor with evidence code ECO:0000269."
    )
    edge(SOD, "cofactor-24d56d9c917e")["description"] = (
        "The structural comparison reports essentially unchanged zinc-ligand positions. "
        "Cellular zinc occupancy was not measured."
    )
    e = edge(MEP, "edge-033")
    e["description"] = e["description"].replace("direct IspH donor", "direct IspG donor")
    q = qualifier(edge(MEP, "mep-curated-012"))
    q["description"] = q["description"].split(" FDP was tested")[0]
    edge(PIP, "location-8aa8513cd905")["description"] = (
        "The activity location is projected from the UniProtKB P42837 vacuolar membrane annotation."
    )
    edge(GMP, "gmp-curated-007")["description"] = (
        "Mycophenolic acid inhibited Imd3 in the tested preparations. Protein induction in vivo "
        "is a separate observation."
    )
    edge(GMP, "gmp-curated-008")["description"] = (
        "Imd4 inhibition is inferred from a preparation in which untagged Imd4 co-purified "
        "with tagged Imd3. These data do not isolate the Imd4 response."
    )
    edge(HIS, "edge-075")["description"] = (
        "The reference protein annotation supports the activity assignment. "
        "Isolated-monomer sufficiency and cellular flux remain unresolved."
    )
    edge(HIS, "edge-081")["description"] = (
        "The HisG complex is assigned to RHEA:18475. The protein evidence does not establish "
        "isolated-monomer sufficiency or cellular flux."
    )
    for i in (26156, 26157):
        e = edge(EUT, f"option-gtp-ENZRXN-{i}")
        first = e["description"].split(" Alternative GTP")[0]
        assert e["description"].count(first) == 2
        e["description"] = (
            first + " GTP served as an alternative phosphoryl donor in the coupled "
            "acetate kinase assay with 6.6 mM MgCl2. The assay does not establish a physiological "
            "GTP preference or change the canonical ATP/ADP equation."
        )
    for i in (2, 7):
        for ev in edge(MG, f"smp0002091-edge-{i:03}")["evidence"]:
            if "source_assertion" in ev:
                ev["source_assertion"] = ev["source_assertion"].removesuffix(
                    " The native NADP(+) and NAD(+) references have charge +1, not zero."
                )
    for key, desc in {
        "edge-024": "Ddp1 activity is assigned to hydrolysis of 1-IP7 to IP6.",
        "edge-040": "The directed Rhea reaction consumes one 1,5-IP8.",
        "edge-050": "The directed Rhea reaction consumes one 1-IP7.",
        "edge-062": "The directed Rhea reaction produces one 1-IP7.",
        "inositol-curated-013": (
            "An isolated Vip1 phosphatase domain supported 1-position hydrolysis in vitro. "
            "A physiological flux ratio remains unresolved."
        ),
        "inositol-curated-014": "Ddp1 activity is assigned to hydrolysis of 5-IP7 to IP6.",
    }.items():
        edge(INS, key)["description"] = desc
    for i in (17, 18):
        e = edge(TYR, f"edge-{i:03}")
        e["description"] = (
            "The TyrA activity assignment comes from the reference entry. "
            "Experimental preparations are qualified separately."
        )
    for i in (1, 2):
        e = edge(FRL, f"fructoselysine-curated-{i:03}")
        e["description"] = e["description"].split(" The imported reaction")[0]

    # #1052–1055. These preparations and kinetic values have distinct scopes.
    e = edge(HOM, "curated-023")
    e["description"] = e["description"].split(" Hsu1 K376A")[0]
    q = qualifier(edge(HOM, "curated-024"))
    q["description"] = q["description"].replace("; Met15 also size exclusion", "")
    e = edge(HOM, "curated-025")
    e["description"] = e["description"].split("; Hsu1 postreaction")[0] + "."
    for key, enzyme in (("edge-068", "ArgI"), ("edge-070", "ArgF")):
        e = edge(ARG, key)
        e["description"] = e["description"].replace("ArgI or ArgF", enzyme)
    for i in (13, 14):
        q = qualifier(edge(ARG, f"arginine-curated-{i:03}"))
        for item, key in [(q, "description"), (q["evidence"][0], "source_assertion")]:
            item[key] = item[key].removesuffix(" PuuE contribution depends on expression context.")
    for i in (55, 56, 57, 58, 59, 60, 62, 63, 64, 65, 66):
        e = edge(PCH, f"pch-edge-{i:03}")
        first, rest = e["description"].split(" Functional gene-product", 1)
        repeated = first.split(";")[0] + "." if i == 63 else first
        assert rest.count(repeated) == 1, i
        e["description"] = first + " Functional gene-product" + rest.replace(" " + repeated, "")
    e = edge(SHI, "shikimate-ii-015")
    assert e["evidence"][0] == e["evidence"][2]
    e["evidence"].pop(2)
    e["description"] = e["description"].replace(" Native substrate Km is 46.6 mM.", "")


def render(original, before, after):
    """Only re-emit individual changed edge, participant or reference mappings."""
    changes = []
    for field in ("mechanistic_edges", "participants", "references"):
        for a, b in zip(before[field], after[field], strict=True):
            if a == b:
                continue
            assert a["id"] == b["id"]
            pattern = r"(?m)^(?:- |  )id: " + re.escape(a["id"]) + r"\n"
            match = re.search(pattern, original[original.index(field + ":\n") :])
            assert match, a["id"]
            start = original.index(field + ":\n") + match.start()
            if original[start] != "-":
                start = original.rindex("\n- ", 0, start) + 1
            stop = re.search(r"(?m)^\S", original[start + 1 :].split("\n", 1)[1])
            end = original.index("\n", start) + 1 + stop.start() if stop else len(original)
            if b == dict(a, knowledge_level="prediction"):
                pos = end
                if a["id"] in {"smp0002091-edge-019", "smp0002091-edge-020"}:
                    pos = original.index("\n", start) + 1
                changes.append((pos, pos, "  knowledge_level: prediction\n", a["id"]))
                continue
            replacement = yaml.safe_dump([b], allow_unicode=True, sort_keys=False, width=100)
            changes.append((start, end, replacement, a["id"]))
    for start, end, new, _ in sorted(changes, reverse=True):
        original = original[:start] + new + original[end:]
    return original, [key for *_, key in changes]


def run():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--apply", action="store_true")
    p.add_argument("slugs", nargs="*")
    args = p.parse_args()
    names = {line.split()[0] for line in PREDICTIONS.strip().splitlines()}
    names.update([SBP, THI, MENA, TRE, CAT, PEA, EMC, MEP, SOD, PIP, HIS, EUT, MG, INS, TYR, FRL])
    names.update([ARG, PCH, SHI])
    names.update([GAL, AAS])
    names.update([CHI, PUT, SBN])
    assert names.isdisjoint(EXCLUDED)
    paths = {s: Path("data/pathways") / (s + ".yaml") for s in sorted(names)}
    raw = {
        s: subprocess.check_output(["git", "show", f"{HEAD}:{path}"]).decode()
        for s, path in paths.items()
    }
    loader = getattr(yaml, "CSafeLoader", yaml.SafeLoader)
    old = {s: yaml.load(data, Loader=loader) for s, data in raw.items()}
    new = copy.deepcopy(old)
    correct(new)
    plan = {}
    for s, path in paths.items():
        data, keys = render(raw[s], old[s], new[s])
        if not keys:
            continue
        assert yaml.load(data, Loader=loader) == new[s], s
        validate_record(new[s])
        assert path.read_text() in {raw[s], data}, s
        plan[s] = data
        print(s, *keys)
    if args.apply:
        for s in args.slugs or plan:
            if paths[s].read_text() != plan[s]:
                paths[s].write_text(plan[s])
            assert paths[s].read_text() == plan[s]


if __name__ == "__main__":
    run()
