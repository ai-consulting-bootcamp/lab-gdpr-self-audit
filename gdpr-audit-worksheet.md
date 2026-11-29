# Nilaris GDPR audit worksheet

**Armin Seyfi · 29 November 2026 · Proposed pilot at an EEA industrial trader**

For each row, a retention period listed as a target is a proposed pilot cap for counsel and operational validation. Current production periods are unknown. EEA transfer status remains unverified for all hosted services, support and backup paths. Access outside the EEA requires the actor-specific analysis in Phase 2. The evidence in this package covers the controlled prototype and a separate local simulation.

## Phase 1 · Personal data inventory

| Data category | Source | Purpose | Retention period | Crosses EEA border? |
| --- | --- | --- | --- | --- |
| P1 · RFQ names, work emails, direct numbers and signatures | Customer and supplier records in Drive | Capture a fixed source revision and handle retry or duplicate detection. Contacts may be present in the file but serve no intake purpose. | Proposed raw working copy ≤7 days. Keep only necessary source reference and job state beyond this window. | Unknown for Drive, worker storage, backups and support. |
| P2 · Contact and authorship details or other identifiers in document text | Page text extracted from historical quotations and offers | Infer reusable technical fields and units. Exclude contact information and unnecessary free text before any model request. | Proposed transient working text ≤24 hours. API request, response and abuse-monitoring retention unknown. | Possible if sent or independently accessible to a recipient outside the EEA. Actual route unverified. |
| P3 · Identifiers in page excerpts and linked document references | Captured quotation documents and model responses | Let the technical reviewer validate a proposed field. Retain the minimum technical excerpt or an access-controlled pointer. | Proposed unapproved evidence ≤30 days. Review approved evidence at 90 days and retain a minimised record where needed. | Unknown for database, backups and support. API output can also contain echoed input. |
| P4 · Staff account identifier, review edits and approval timestamps | Client reviewer or administrator | Authenticate contributors and document who approved each schema revision. | Proposed approval records ≤12 months for pilot oversight, subject to justified changes. | Unknown for hosting, identity provider if one is added, and support access. |
| P5 · Account or source identifiers in access and job logs, IP addresses where captured | Drive audit logs, application and infrastructure | Investigate faults, security events and misuse. Minimise linkable fields and omit document text. | Proposed application logs ≤30 days by default. Confirm provider logs and scoped incident holds. | Unknown for log services, Drive audit trail, backups and support. |
| P6 · Reviewer identity or personal data in workbook if improperly included | Approved PostgreSQL version and any linked evidence | Share the approved equipment field list with authorised staff. A field-only workbook has no intended personal-data purpose. | Proposed authorised workspace copy reviewed at 90 days. Unmanaged copies may persist. | Unknown if later shared outside the EEA, stored on foreign-hosted services, or accessed by external recipients. |

**Further processing.** The quotation documents were originally collected to handle commercial enquiries. P1–P3 reuse the files to derive and verify a reusable field list. The client should record the Article 6(4) compatibility factors where relevant, including the link between purposes, the collection context and expectations, the nature of the data, consequences for people and safeguards. The proposed reuse should remove contact data and preserve restricted evidence links. If the analysis cannot justify the reuse, switch to templates or authorised synthetic sources and obtain counsel's view on any lawful route before using real records. Vendor training and unrelated reuse are outside this pilot. [GDPR, Articles 5, 6 and 13–14](https://eur-lex.europa.eu/eli/reg/2016/679/oj).

## Phase 2 · Role map and transfers

| Entity | Provisional GDPR role | Processing activity | DPA status |
| --- | --- | --- | --- |
| Client industrial trader | Controller | Chooses and authorises the files, defines purposes and retention, handles notices and rights. | Must enter Article 28 terms with processors. Execution not evidenced. |
| Nilaris team | Processor when acting on documented client instructions. Assess separate controller status for any independently determined processing. | Ingests, extracts, routes authorised data, hosts review and provides support. | Client–Nilaris Article 28 agreement required if Nilaris handles personal data. Execution not evidenced. |
| OpenAI contracting entity | Potential subprocessor for client-directed model inference if engaged by Nilaris. Independent purposes such as provider-run monitoring require a fact-specific review. | Processes any transmitted payload and returns schema candidates. Confirm actual product, endpoint, account settings and service terms. | Prior controller authorisation and equivalent processor obligations under Article 28(2) and (4) if applicable. Execution not evidenced. |
| Google workspace contracting entity | Potential direct processor for the client's Drive account. Assess any vendor purposes separately. | Stores and serves historical files and records applicable workspace events. | Verify client–Google Article 28 agreement and account-specific terms. |
| Hosting, backups, managed logs and identity vendors if purchased | Potential direct processors or subprocessors according to the contracting chain. PostgreSQL software itself is not a recipient. | Store or access application, identity, log or backup data. | Vendors and contracts not evidenced. Verify before enabling. |

No joint determination of purposes and essential means was identified. Reassess actual activities rather than relying on vendor labels. A supplier or customer organisation may be an independent controller for its own upstream correspondence.

For each route, identify exporter and importer legal entities, processing and remote-support locations, and onward recipients. A separate recipient outside the EEA can create a Chapter V transfer through remote access even with EEA storage. Current mechanism for each vendor path is **TBD — legal review**. If a relevant adequacy decision covers the specific recipient and activity, document Article 45 coverage, including current certification and scope where relying on the EU–US Data Privacy Framework. Otherwise identify Article 46 safeguards, such as the correct SCC module where applicable, destination-law assessment and supplementary measures. An Article 28 contract alone does not establish a transfer mechanism. [EDPB transfer guidance](https://www.edpb.europa.eu/documents/guideline/guidelines-052021-on-the-interplay-between-the-application-of-article-3-and-the_en) · [EU–US Data Privacy Framework](https://commission.europa.eu/law/law-topic/data-protection/international-dimension-data-protection/eu-us-data-transfers_en) · [Commission SCC decision](https://eur-lex.europa.eu/eli/dec_impl/2021/914/oj).

## Phase 3 · Lawful basis and legitimate interests

The table assesses the client's basis. A processor acts under documented instructions for the same client purpose. Any separate vendor purpose needs a separate analysis.

| Purpose | Proposed lawful basis | One-line justification | Flag for legal review? |
| --- | --- | --- | --- |
| P1 · Capture and deduplicate | TBD — legal review. Candidate Article 6(1)(f). | Exact revision handling supports reliable intake. The necessity of copying a full historical document needs compatibility and necessity review. | Yes |
| P2 · Infer technical field definitions | TBD — legal review. Candidate Article 6(1)(f) if residual identifiers cannot reasonably be avoided. | Valid technical fields help the client prepare quotations, while contact details have no role in the inference. | Yes |
| P3 · Verify against evidence | TBD — legal review. Candidate Article 6(1)(f). | Evidence supports engineering checks. An access-controlled reference or reduced excerpt may be sufficient. | Yes |
| P4 · Identify authorised contributors and record approval | Provisional Article 6(1)(f). | A minimal named audit trail helps ensure that only authorised reviewers can approve a schema and allows the decision to be traced. | Yes, confirm the balance and applicable staff rules |
| P5 · Secure and troubleshoot the system | Provisional Article 6(1)(f). | Limited security and operational logs are needed to investigate misuse and reconcile failed jobs. | Yes, confirm the balance and scope |
| P6 · Publish an approved workbook | GDPR basis unnecessary for output free of personal data. Any identifiable export is TBD — legal review. | The field list can be shared using the version ID alone, without names, raw excerpts or personal contact details. | Yes if any identifiable information remains |

| Candidate LIA | Legitimate interest | Necessity and less intrusive alternatives | Balancing and position |
| --- | --- | --- | --- |
| P1–P3 · Historical-document reuse | Reduce time creating accurate, reusable schema definitions and preserve evidence for expert verification. | Test de-identified templates first. If they are insufficient, restrict files and pages, mask identifiers, minimise source retention, and send only necessary technical values. | Contacts supplied details for a quotation. They may not expect secondary model processing or a long-lived evidence copy. Incomplete knowledge of notices, extent and vendor access leaves the balance unresolved. **TBD — legal review.** |
| P4 · Approval accountability | Attribute consequential changes to an authorised reviewer and investigate approval errors. | Use a staff account ID and timestamp. Anonymous approvals cannot be verified. An internal ID and targeted access reduce exposure. | Routine accountability is reasonably foreseeable with notice and restricted access. Avoid productivity ranking and review the retention period with the client. Provisionally supportable. |
| P5 · Security and fault investigation | Detect unauthorised access and diagnose failures. | Use event IDs, timestamps and bounded security metadata. Limit IP or identity data to events that need attribution and omit payloads. | Limited scope and short retention can reduce privacy impact. Continuous behavioural monitoring or secondary HR use would change the balance. Provisionally supportable subject to log inspection. |

Article 6(1)(b) requires necessity for a contract with the individual or steps at their request. A corporate purchase relationship alone cannot justify all processing of its staff's details. No specific legal obligation has been identified for this proposed reuse. [GDPR, Article 6](https://eur-lex.europa.eu/eli/reg/2016/679/oj).

## Phase 4 · Risks and rights

**Article 9.** The intended inputs and outputs contain equipment specifications and may contain ordinary business contacts. No special-category fields or inferences are part of the approved design, but an unexpected free-text note could disclose health or another protected category. No Article 9(2) condition has been established for this pilot, so require prevention or quarantine and a documented escalation path before real-file processing.

**Article 22.** The system proposes equipment fields rather than deciding any matter concerning an individual. Engineering review is required for schema approval, and the assessed processing has no solely automated decision with legal or similarly significant effects on a person. Reassess if the tool later rates individuals or controls access to a service.

**DPIA.** One EDPB criterion is provisionally met for a real-file pilot, innovative technology applied to historical records. Two other criteria need particular verification, matching or combining personal datasets beyond the demonstrated workflow and vulnerability if employee activity becomes more than incidental audit metadata. One criterion can still warrant a DPIA if the processing is likely high risk, and two generally indicate a DPIA. The client DPO should check the applicable supervisory authority list and record the decision before real-file use.

| Official EDPB criterion | Finding for the bounded pilot |
| --- | --- |
| Evaluation or scoring of people | No. The model proposes equipment fields. |
| Automated decisions with legal or similarly significant effects | No for the assessed workflow. |
| Systematic monitoring | Not evidenced. Routine access logging needs scope review if expanded into systematic staff monitoring. |
| Sensitive or highly personal data | Not intended. Verify sampling and quarantine, since free text can introduce it. |
| Large-scale processing | Not evidenced. Verify volume, duration, population and geography before expanding. |
| Matching or combining datasets | Not evidenced for personal data. Verify that archive correlation or enrichment does not unexpectedly join identity data across sources. |
| Vulnerable data subjects | Conditional. Employees may be vulnerable in an employment context. Confirm review logs are limited to accountability and assess whether the employee flow meets this criterion. |
| Innovative technology or organisational solution | Yes, conservatively assumed for model-assisted inference on a historical archive. |
| Processing that prevents a right, service or contract | No for the assessed workflow. International transfers are a separate Chapter V risk and do not themselves substitute for this criterion. |

**Rights and friction.** Access and rectification are likely to be difficult because a name can occur in a source, an evidence excerpt, a model trace or a workbook, and current records are indexed by document and job rather than data subject. Erasure or restriction may require propagation to captures, vendors, backups and workbook holders, and immutable schema versions call for evidence severance, access restriction or a documented exception where applicable. Objections to Article 6(1)(f) processing need a workflow for the controller to determine whether to stop the affected reuse, and no timely end-to-end response has been demonstrated. Article 12(3) generally calls for action information within one month, with a possible two-month extension in qualifying cases if the person is informed within the first month. [GDPR, Articles 9, 12, 15–18, 21–22 and 35](https://eur-lex.europa.eu/eli/reg/2016/679/oj) · [EDPB DPIA criteria](https://www.edpb.europa.eu/sme/be-compliant/be-compliant_en).

## Phase 5 · Law stacking

- **AI Act.** The earlier audit treated the workflow as non-high-risk with potential Article 50 duties. Clear AI interaction notices and detectable marking of in-scope generated outputs, plus Article 4 AI literacy, are distinct from GDPR obligations. [EU AI Act](https://eur-lex.europa.eu/eli/reg/2024/1689/oj).
- **ePrivacy.** No optional tracking is evidenced. Inspect terminal storage and access before deploying. In Germany, consent is generally required unless an exception applies, such as strictly necessary storage for an expressly requested service. Stored RFQs may contain correspondence, so check confidentiality and source authority if mail or a communications service is added. Consent compliance for optional tracking is unverified. [ePrivacy Directive, Article 5](https://eur-lex.europa.eu/legal-content/en/TXT/?uri=CELEX%3A32002L0058) · [TDDDG §25](https://www.gesetze-im-internet.de/ttdsg/__25.html).
- **Data Act.** No connected-product or IoT data is used. Technical pump descriptions are ordinary documents here. Review switching rules if a future hosted Nilaris offer qualifies as a data processing service. [Data Act](https://eur-lex.europa.eu/eli/reg/2023/2854/oj).
