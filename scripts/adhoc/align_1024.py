"""PR 1024, 2026-12-30. Replay #1060–1068 from pinned records and existing
edge evidence. Dry-run first. With --apply write only the selected owned YAML.
"""

import argparse
import copy
import subprocess
from collections import Counter
from pathlib import Path

import yaml
from resolve_1024 import EXCLUDED, HEAD, by_id, qualifier, render

from pathwaymech.schema import validate_record

NAR = "nitrate-reduction-i-denitrification"
GPD = "glycerol-biosynthesis"
PA = "phosphatidate-biosynthesis-ii-the-glycerol-3-phosphate-pathway"
TYR = "tyrosine-biosynthesis"
SH = "shikimate-degradation-i"
ACE = "acetogenesis"
LIP = "lipoate-biosynthesis-and-incorporation-i"
ACT = "actinorhodin-biosynthetic-gene-cluster"
T1 = "thiamin-diphosphate-biosynthesis-escherichia-coli"
T2 = "thiamine-diphosphate-biosynthesis-i"
TZ = "thiazole-biosynthesis-i-escherichia-coli"
ARG = "l-arginine-biosynthesis-ii-acetyl-cycle"
GLY = "aerobic-glycerol-degradation"
MYC = "mycothiol-biosynthesis"
CYS = "mycobacterium-cysteine-synthesis-from-o-phosphoserine"
PG = "peptidoglycan-cytoplasmic-synthesis-and-recycling-pathways"
PHO = "phospholipid-biosynthesis"
NAMES = (NAR, GPD, PA, TYR, SH, ACE, LIP, ACT, T1, T2, TZ, ARG, GLY, MYC, CYS, PG, PHO)


def edit(slug, d):
    edges = by_id(d["mechanistic_edges"])
    if slug == NAR:
        a, b = (edges[f"denitrification-edge-0{i}"]["evidence"][-1] for i in (46, 47))
        assert a["reference_id"] == b["reference_id"] == "PMID:16391109"
        assert a["source_locator"] == b["source_locator"]
        a["quote"], b["quote"] = b["quote"], a["quote"]
        e = edges["denitrification-edge-002"]
        assert e["evidence"][-1]["quote"] == "conclusively experimentally proven"
        e["evidence"].pop()
        e["description"] = e["description"].split(" The authors explicitly")[0]
    if slug in (GPD, PA):
        edge = edges["edge-013" if slug == GPD else "edge-017"]
        assert edge["subject"] == "SGD:S000002180"
        q = qualifier(edge)
        q["description"] = q["description"].split(" Gpd2 kinetics")[0]
        q["evidence"][0]["source_assertion"] = q["description"]
        for ev in edge["evidence"]:
            if ev["reference_id"] == "PMID:9171333":
                ev["source_assertion"] = ev["source_assertion"].replace(
                    "Gpd2 crude-extract kinetics used DHAP and NADH; the double", "The double"
                )
    if slug == TYR:
        for i in (43, 45, 46):
            e = edges[f"curated-{i:03}"]
            assert "NADP+" in e["subject"] + e["object"]
            e["description"] = e["description"].replace("NAD-dependent", "NADP-dependent")
        for i in (49, 50):
            edges[f"curated-{i:03}"]["knowledge_level"] = "prediction"
    if slug == SH:
        for i in (24848, 24849):
            ref = by_id(d["references"])[f"RHEA:{i}"]
            ref["source_version"] = ref["source_version"].replace(
                "DHQ dehydration", "3-dehydroshikimate dehydration"
            )
    if slug == ACE:
        edges["pool-hyd-rnf"]["knowledge_level"] = "prediction"
        for name, edge in edges.items():
            if name.startswith("rnf-"):
                q = qualifier(edge)
                assert "His tag" in q["description"], name
                q["kind"] = "experimental_construct"
    if slug == LIP:
        qualifier(edges["lipoate-edge-019"])["kind"] = "experimental_construct"
    if slug == ACT:
        for i, panel in ((3, "G/H"), (4, "C/D")):
            e = edges[f"actVA-component-{i}"]
            ev = e["evidence"][0]
            ev["source_locator"] = ev["source_locator"].replace(
                "Fig.2G/H for ActVA-ORF3 or Fig.2C/D for ActVA-ORF4",
                f"Fig.2{panel} for ActVA-ORF{i}",
            )
            for item in (ev, qualifier(e)["evidence"][0]):
                assert item.pop("assay_taxon") == "NCBITaxon:100226"
    for name, e in edges.items():
        desc = e.get("description", "")
        if slug == T1 or (
            slug == T2
            and name.startswith("thiamine-edge-")
            and int(name[-3:]) in (*range(18, 31), *range(38, 60))
        ):
            desc = desc.replace(
                " Protein states denote whole carriers; reactive-part accounting "
                "cancels unchanged carrier families.",
                "",
            )
        if slug == T2 and name in {f"thiamin-curated-{i:03}" for i in (7, 8, 11, 12, 13, 14)}:
            desc = desc.replace(
                "Protein-carrier recycling denotes a reusable state class; it", "This"
            )
        if slug == TZ and name in {f"smp0002055-edge-{i:03}" for i in range(1, 14)}:
            desc = desc.replace(
                " Whole ThiS carrier states retain their protein context; "
                "only unchanged protein remainder cancels in balance.",
                "",
            )
        if slug == ARG and name in {f"curated-handoff-{i:03}" for i in (1, 2, 3, 4, 6, 7, 8)}:
            desc = desc.split(" N-acetylglutamate recycling")[0]
        if slug == GLY and "gomodel:GLYCEROL-KIN-RXN" in (e["subject"], e["object"]):
            desc = desc.split(" Ubiquinone-6 chain-length specificity")[0]
        if slug in (MYC, CYS) and e["predicate"] in ("occurs_in", "located_in"):
            desc = desc.split(" Corrected native ionic forms")[0].split(" Any corrected ionic")[0]
        if slug == PG and name.startswith("pg-location-") and e["object"] == "GO:0005737":
            desc = desc.replace(
                "Membrane attachment does not assign every reaction center "
                "to the cytoplasmic side, and source organism",
                "Source organism",
            )
        if slug == PHO and name == "cofactor-4f48b265fa2b":
            desc = (
                "The reviewed Psd1 family rule assigns a covalently bound pyruvoyl group "
                "(ECO:0000255). Processing experiments support maturation but do not "
                "directly establish prosthetic-group chemistry."
            )
        if desc:
            e["description"] = desc


def quotes(item):
    if isinstance(item, dict):
        if "quote" in item:
            yield item["reference_id"], item["quote"]
        for child in item.values():
            yield from quotes(child)
    elif isinstance(item, list):
        for child in item:
            yield from quotes(child)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--apply", action="store_true")
    p.add_argument("slugs", nargs="*", choices=None)
    args = p.parse_args()
    plan = {}
    for s in NAMES:
        assert s not in EXCLUDED
        path = Path("data/pathways") / (s + ".yaml")
        original = subprocess.check_output(["git", "show", f"{HEAD}:{path}"]).decode()
        loader = getattr(yaml, "CSafeLoader", yaml.SafeLoader)
        old = yaml.load(original, Loader=loader)
        new = copy.deepcopy(old)
        edit(s, new)
        assert not Counter(quotes(new)) - Counter(quotes(old))
        text, ids = render(original, old, new)
        assert ids and yaml.load(text, Loader=loader) == new, s
        assert path.read_text() in (original, text), s
        validate_record(new)
        print(s, len(ids), *ids)
        plan[s] = (path, text)
    if args.apply:
        for s in args.slugs or plan:
            path, text = plan[s]
            if path.read_text() != text:
                path.write_text(text)
            assert path.read_text() == text


if __name__ == "__main__":
    main()
