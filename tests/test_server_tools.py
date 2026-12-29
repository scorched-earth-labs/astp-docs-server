"""Tests for the MCP tool logic (pure functions, no `mcp` dependency).

Run against the real open corpus; skipped if it isn't resolvable.
"""
import pytest

from astp_docs.core import Retriever
from astp_docs import toolkit as tools

try:
    from astp_docs_server.open_corpus import build_open_corpus_spec

    _spec = build_open_corpus_spec()
except FileNotFoundError:
    _spec = None

pytestmark = pytest.mark.skipif(
    _spec is None, reason="astp open docs not resolvable (set ASTP_PROTOCOL_DIR)"
)


@pytest.fixture(scope="module")
def r():
    return Retriever.from_spec(_spec)


def test_search_spec_returns_hits(r):
    out = tools.search_spec(r, "position-binding leaf hash preimage", k=5)
    assert out["search_method"] == "tfidf-local"   # default offline embedder
    assert out["count"] > 0
    assert all("citation" in hit for hit in out["results"])
    assert all(hit["score"] is not None for hit in out["results"])


def test_get_governance_rule_tool(r):
    out = tools.get_governance_rule(r, "G-2")
    assert out["count"] == 1
    assert "Reparenting" in out["results"][0]["text"]


def test_get_conformance_family_tool(r):
    out = tools.get_conformance_vectors(r, "WF")
    ids = {hit["anchor"]["id"] for hit in out["results"]}
    assert "WF-004" in ids and out["count"] >= 3


def test_get_section_prefers_spec(r):
    out = tools.get_section(r, "5.2")
    assert out["results"][0]["doc_id"] == "SPEC"


def test_get_hash_preimage_tool(r):
    out = tools.get_hash_preimage(r, "WorkflowDeclaration", k=5)
    assert out["count"] > 0
    # every returned passage actually discusses a hash
    assert all("hash" in hit["text"].lower() for hit in out["results"])


def test_corpus_info_tool(r):
    info = tools.corpus_info(r)
    # Assert the tool reports what the retriever holds, not a pinned count —
    # this is a test of corpus_info, not of how many rules the protocol has.
    assert len(info["governance_rules"]) == len(r.list_governance_rules())
    assert info["governance_rules"], "corpus_info reported no governance rules"
    # Derived, not restated: the corpus grows with the spec (4.3.0 added
    # CONFORMANCE-REPRODUCIBILITY.md and this line was hard-coded to 13).
    from astp_docs_server.open_corpus import build_open_corpus_spec
    # 12 docs since astp 1.0.0: the three storage-adapter guides left the protocol
    # repository with the adapter (a deployment's, not the protocol's).
    assert info["docs"] == len(build_open_corpus_spec().docs) >= 12


def test_get_test_vectors_returns_the_vendored_file_with_its_digest():
    """The vector file is served verbatim, parsed, with the path and SHA-256 an
    adopter cites, and the newest version is the default."""
    from astp_docs_server.open_corpus import load_test_vectors, list_test_vector_files

    files = list_test_vector_files()
    if not files:
        pytest.skip("no vendored test vectors (run scripts/vendor_corpus.py)")
    assert load_test_vectors()["version"] == load_test_vectors()["available_versions"][-1]
    five = load_test_vectors("5.0.0")
    assert len(five["sha256"]) == 64
    assert five["path"] == "vectors/5.0.0/seal-constructions.json"
    v = five["vectors"]
    assert "episode_root_v2" in v and "witness_and_anchor_v2" in v and "audit_records_v2" in v
    if "6.0.0" in five["available_versions"]:
        six = load_test_vectors("6.0.0")
        assert six["path"] == "vectors/6.0.0/context-commitment.json"
        assert "context_manifest_v1" in six["vectors"] and "episode_root_v3" in six["vectors"]
    with pytest.raises(FileNotFoundError, match="available"):
        load_test_vectors("0.0.1")


def test_every_vector_file_can_be_reached():
    """Each file is served under its version and name, so a version that adds a
    file cannot have it left out unnoticed."""
    from astp_docs_server.open_corpus import list_test_vector_files, load_test_vectors

    for rel in list_test_vector_files():
        _, version, filename = rel.split("/")
        assert load_test_vectors(version, name=filename)["path"] == rel


def test_a_version_with_several_vector_files_lists_them(tmp_path):
    import json

    from astp_docs_server.open_corpus import load_test_vectors, open_corpus_fingerprint

    (tmp_path / "SPEC.md").write_text("# Spec\n")
    for version, name in (("6.0.0", "one"), ("10.0.0", "a"), ("10.0.0", "brand-new")):
        path = tmp_path / "vectors" / version / f"{name}.json"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps({"status": "x", name: 1}))
    d = str(tmp_path)
    listed = load_test_vectors(protocol_dir=d)                              # newest, by number and not by text
    assert listed["version"] == "10.0.0" and "vectors" not in listed
    assert [(f["name"], f["contents"]) for f in listed["files"]] == [("a", ["status", "a"]), ("brand-new", ["status", "brand-new"])]
    for spelling in ("brand-new", "brand-new.json", "vectors/10.0.0/brand-new.json"):
        got = load_test_vectors("10.0.0", d, spelling)
        assert got["vectors"]["brand-new"] == 1 and got["sha256"] == listed["files"][1]["sha256"]
    assert load_test_vectors("6.0.0", d)["vectors"]["one"] == 1             # one file: returned as before
    with pytest.raises(FileNotFoundError, match="brand-new"):
        load_test_vectors("10.0.0", d, "missing")
    before = open_corpus_fingerprint(d)
    (tmp_path / "vectors/10.0.0/brand-new.json").write_text("{}")
    assert open_corpus_fingerprint(d) != before                             # a running bot notices


def test_vector_families_with_a_digit_resolve(r):
    """L3-001 to L3-010 and G41-001 need astp-docs 0.2.1."""
    assert tools.get_conformance_vectors(r, "L3")["count"] == 10
    assert tools.get_conformance_vectors(r, "G41-001")["count"] == 1


def test_mcp_entry_point_imports():
    """The `astp-docs-open` console script is `astp_docs_server.mcp_server:run`.
    Nothing else here imports that module, so an incompatible `mcp` SDK (2.x
    renamed FastMCP) left the suite green while the server itself would not
    start. Importing it is the whole test."""
    pytest.importorskip("mcp")
    from astp_docs_server import mcp_server

    assert callable(mcp_server.run)
    assert callable(mcp_server.get_test_vectors)
