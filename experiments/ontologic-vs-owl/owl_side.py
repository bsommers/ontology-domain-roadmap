# /// script
# requires-python = ">=3.12"
# dependencies = ["rdflib>=7", "pyshacl>=0.26", "owlready2>=0.46"]
# ///
"""The OWL and SHACL half of the comparison. Usage: uv run owl_side.py BFO_CORE_TTL O4T_CHECKOUT

BFO_CORE_TTL is ontology-catalog/vendor/bfo/bfo-core.ttl; O4T_CHECKOUT is a BFO-4-tier clone.
Needs Java for HermiT.
"""
import sys
import tempfile
from pathlib import Path

import owlready2
from pyshacl import validate
from rdflib import OWL, Graph, Namespace, URIRef

HERE = Path(__file__).parent
SH = Namespace("http://www.w3.org/ns/shacl#")


def hermit_unsat(*files: Path) -> list[str]:
    g = Graph()
    for f in files:
        g.parse(f)
    g.remove((None, OWL.imports, None))
    with tempfile.TemporaryDirectory() as d:
        path = Path(d) / "m.owl"
        g.serialize(path, format="xml")
        world = owlready2.World()
        world.get_ontology(path.as_uri()).load()
        try:
            owlready2.sync_reasoner_hermit(world, debug=0)
        except owlready2.OwlReadyInconsistentOntologyError:
            return ["INCONSISTENT"]
        return sorted(c.iri for c in world.inconsistent_classes() if c is not owlready2.Nothing)


def shacl(o4t: Path, *data: str) -> list[str]:
    dom = o4t / "domains/software-dev"
    g, shapes = Graph(), Graph().parse(dom / "shapes/software-dev.shacl.ttl")
    for f in [o4t / "ontology/tier1-bfo.ttl", o4t / "ontology/tier2-middle.ttl",
              dom / "ontology/tier3-software-dev.ttl", *(dom / d for d in data)]:
        g.parse(f)
    _, report, _ = validate(g, shacl_graph=shapes, inference="rdfs", advanced=True)
    return sorted(str(m) for r in report.subjects(SH.resultMessage) for m in report.objects(r, SH.resultMessage))


bfo, o4t = Path(sys.argv[1]), Path(sys.argv[2])
print("HermiT, BFO alone:            ", hermit_unsat(bfo) or "coherent")
print("HermiT, BFO + category error: ", hermit_unsat(bfo, HERE / "owl/bfo-category-error.ttl") or "coherent")
clean = "data/software-dev-ops.ttl"
print("SHACL SD1, clean data:        ", shacl(o4t, clean) or "no findings")
print("SHACL SD1, self-approved:     ", shacl(o4t, clean, "fixtures/self-approved-release.ttl") or "no findings")

exported = HERE / "out/owl/ontology.owl"
if exported.exists():
    g, core = Graph().parse(exported), Graph().parse(bfo)
    obo = {s for s in g.subjects() if isinstance(s, URIRef) and "/obo/BFO_" in s}
    real = {s for s in core.subjects() if isinstance(s, URIRef)}
    print(f"OntoLogic OWL export: {len(obo & real)} of {len(obo)} BFO IRIs exist in BFO 2020;",
          f"{len(list(g.triples((None, OWL.disjointWith, None))))} disjointness axioms")
