"""Tests that the README does not claim more than the code delivers.

The README used to advertise "pack, verify, attest", which this repository
does not implement, and to offer a "certificate for trade compliance" that
was titled Disease-Free regardless of the evidence. These checks fail if
those claims come back.
"""

from pathlib import Path

README = (Path(__file__).parent.parent / "README.md").read_text(encoding="utf-8")
# collapse whitespace so a phrase is not broken by a line wrap
FLAT = " ".join(README.lower().split())


def test_readme_does_not_claim_bundle_verification_and_attestation():
    assert "pack, verify, attest" not in FLAT
    assert "pack, verify and attest" not in FLAT


def test_readme_does_not_call_the_export_a_compliance_certificate():
    assert "Disease-Free Compliance Certificate" not in README
    assert "certificate for trade compliance" not in FLAT


def test_readme_states_what_the_export_is_not():
    assert "not a laboratory result" in FLAT
    assert "has not yet been validated against field data" in FLAT


def test_readme_documents_the_exit_codes():
    assert "exit codes" in FLAT
