# Accountability and privacy by design

**Scope** Proposed model inference on historical quotation files.

**Accountability decision.** The available evidence supports the existence of a controlled technical prototype and an expert approval gate. It cannot demonstrate lawful or compliant production processing of client personal data.

| Evidence a regulator could ask for | Current status |
| --- | --- |
| Data-flow inventory and first-pass purpose map | Partial. This worksheet and the prototype run summaries exist. Confirm real deployment flows and recipients. |
| Article 30 processing records, where required | Not evidenced. Establish the applicable controller and processor records before the pilot. |
| Article 28 agreements, instructions, subprocessor authorisations and locations | Not evidenced. Obtain executed agreements and current lists. |
| Chapter V transfer inventory and relevant assessment or adequacy evidence | Not evidenced. Confirm actual routing, support and onward recipients. |
| Article 6(4) compatibility record and approved LIAs | Not evidenced. Worksheet contains preliminary analysis. |
| Articles 13–14 privacy notices and delivery evidence | Not evidenced. Review notices and document how and when they reach staff and external contacts. |
| DPIA screening, and completed DPIA if required | Screening draft exists. Controller approval and applicable supervisory list review are not evidenced. |
| Retention and deletion schedule, backup restore rules and proof of enforcement | Not evidenced. Worksheet provides proposed caps. |
| Rights procedures, Article 32 controls and breach records or process | Partial. Read-only test intake and approval evidence exist. Rights rehearsal, production access controls and incident exercises are not evidenced. |
| Policy for export and accountable handling of evidence | Partial. A separate local Excel replay exists. Client access and downstream deletion remain unverified. |

Counsel can resolve the model-API transfer question using the proposed payload field list, the vendor's actual contracting entity and product, account-specific data settings, processor terms, subprocessors, support locations, and evidence of retention, onward access and deletion. Supply the proposed alternatives and the justification for any residual personal data.

## Privacy-by-design check

| Design principle | Current state | Status | Change before a real-file pilot |
| --- | --- | --- | --- |
| Data minimisation | Whole synthetic PDFs were used in prototype tests. The local simulation uses a fixed technical field list. | Unknown | Deploy and verify a minimisation gate before the live API call. Inspect actual outbound data and logs. |
| Purpose binding | Project purpose is documented. Technical and contractual restrictions on real-file reuse are unverified. | Unknown | Use an approved input folder, separate credentials and routing, and enforce the approved configuration. |
| Access controls | Read-only Drive access and expert review were demonstrated in bounded tests. Production scopes are unknown. | Unknown | Test access end to end for capture, evidence, draft, approval, export and support. |
| Retention enforcement | No automated enforcement evidence for real files, logs or backups. | Unknown | Set deletion timers and verify purge and backup restore behaviour. |
| Rights workflow | No end-to-end rights rehearsal is evidenced. | Unknown | Map all copies and rehearse a response within the statutory one-month default. |
| Incident response | No documented operational rehearsal is evidenced. | Unknown | Assign escalation, have processors notify the controller without undue delay, and test the applicable Article 33 notification timeline. |

The controller generally notifies the authority within 72 hours of awareness when feasible, unless the breach is unlikely to pose risk. Assess Article 34 communication separately when high risk is likely. [GDPR, Articles 5(2), 24–25, 28, 30, 32–35](https://eur-lex.europa.eu/eli/reg/2016/679/oj).
