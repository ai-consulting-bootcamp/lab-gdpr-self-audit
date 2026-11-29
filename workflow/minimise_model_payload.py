"""A local design check for a structured pump RFQ, with no network access."""
import argparse
import json
import math
from pathlib import Path


TECHNICAL_FIELDS = {"flow_m3_h", "pressure_bar", "material"}
MATERIALS = {"cast iron", "stainless steel", "bronze"}


def positive_number(value):
    return (
        type(value) in (int, float)
        and 0 < value <= 1_000_000
        and math.isfinite(value)
    )


def build_model_payload(document):
    if not isinstance(document, dict) or document.get("document_kind") != "pump_rfq":
        raise ValueError("Unsupported document format")

    technical = document.get("technical")
    if not isinstance(technical, dict) or technical.keys() != TECHNICAL_FIELDS:
        raise ValueError("Unexpected technical fields")
    if not all(positive_number(technical[field])
               for field in ("flow_m3_h", "pressure_bar")):
        raise ValueError("Invalid numeric field")
    material = technical["material"]
    if not isinstance(material, str) or material not in MATERIALS:
        raise ValueError("Invalid material field")

    return {
        "document_kind": "pump_rfq",
        "technical": {
            "flow_m3_h": technical["flow_m3_h"],
            "pressure_bar": technical["pressure_bar"],
            "material": material,
        },
    }


def check_fixture(document):
    payload = build_model_payload(document)
    canaries = (*document["contacts"].values(), "CANARY-FREE-TEXT")
    if any(canary in json.dumps(payload) for canary in canaries):
        raise RuntimeError("A fixture canary appeared in the payload")

    tainted_document = {
        **document,
        "technical": {**document["technical"], "material": document["contacts"]["email"]},
    }
    try:
        build_model_payload(tainted_document)
    except ValueError as error:
        if str(error) != "Invalid material field":
            raise
    else:
        raise RuntimeError("A tainted material field was accepted")

    return {
        "checks": {
            "technical_payload_matches_expected": payload == {
                "document_kind": "pump_rfq",
                "technical": {"flow_m3_h": 12, "pressure_bar": 6, "material": "cast iron"},
            },
            "fixture_contact_and_note_canaries_absent": True,
            "tainted_material_rejected": True,
        },
        "model_api_calls": 0,
        "final_candidate_payload": payload,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("fixture", type=Path)
    args = parser.parse_args()
    document = json.loads(args.fixture.read_text(encoding="utf-8"))
    result = check_fixture(document)
    if not all(result["checks"].values()):
        raise SystemExit("Fixture output did not match expected technical fields")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
