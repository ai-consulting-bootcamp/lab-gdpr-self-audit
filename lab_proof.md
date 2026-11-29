# Lab proof · Audit your own project through the GDPR lens

**Nilaris Project 3 · Armin Seyfi · 29 November 2026**

**Recommendation** Proceed with conditions. Keep testing on synthetic data while the client confirms lawful reuse of historical RFQs, vendor contracts and transfer safeguards, and operational controls for real documents.

## File map

| File | What it covers |
| --- | --- |
| [Data processing brief](data-processing-brief.md) | Data categories, sources, purposes, processing, locations and effects on people |
| [GDPR audit worksheet](gdpr-audit-worksheet.md) | Phases 1–5, including lawful bases, LIAs, rights, DPIA and law stacking |
| [DPO recommendation memo](dpo-recommendation-memo.md) | Phase 6, decision, sequenced actions and residual risks |
| [Accountability and privacy-by-design checklist](accountability-and-design-checklist.md) | Existing evidence, missing documents and pre-pilot controls |
| [Data-flow diagram source](workflow/gdpr-data-flow.mmd) | Project path and proposed control locations |
| [Minimisation code](workflow/minimise_model_payload.py) | Local check of a proposed control before inference |
| [Synthetic input](evidence/synthetic-rfq-input.json) and [recorded output](evidence/minimisation-run.json) | Fixture, checks, and final candidate payload |

## Evidence from the actual prototype

Project records for 15 November 2026 document read-only acquisition of a retained revision of synthetic `P.pdf` from Google Drive, deterministic processing of the same bytes, and technical evidence including `Flow rate: 12 m3/h`. The reviewer renamed the field to `Volumetric flow rate`, saved draft revision 1 and explicitly approved schema version 1. Backend and UI readbacks were recorded. A separate 16 November experiment exercised the OpenAI API with two synthetic PDFs. The Drive test made no model call. These are summaries of recorded prototype runs. The package contains no original private logs, actual client files, or operating credentials.

## Reproduce the new design check

Run this from the repository root with Python 3.11+ and its standard library.

```sh
python workflow/minimise_model_payload.py evidence/synthetic-rfq-input.json
```

The synthetic input includes a name, email, phone marker and free-text marker as canaries, along with intended pump fields. The run produced the final candidate payload below. It emitted no fixture contact or note canaries, matched the expected technical values, and made zero API calls.

```json
{
  "document_kind": "pump_rfq",
  "technical": {
    "flow_m3_h": 12,
    "pressure_bar": 6,
    "material": "cast iron"
  }
}
```

**Negative test and limitation.** When the check put the synthetic email in the `material` field, the allowlist rejected it instead of producing a candidate payload. The gate only handles three already structured fields in this fixture. Unstructured PDFs, address variants, signatures, indirect identifiers and sensitive free text require other controls. This simulation gives no evidence of production redaction, end-to-end deletion, vendor compliance, or deployment of the gate in Nilaris.
