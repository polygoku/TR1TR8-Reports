# NYC TR1 and TR8 Inspection Report Workflow

Revision date: 2026-12-11

## 1. Purpose and controlling rule

Use this guide to plan, perform, document, correct, and close out TR1 special/progress inspections and TR8 Energy Code progress inspections. It deliberately emphasizes hold points and evidence that can decide whether an inspection can be certified.

The approved construction documents and the code/rule edition governing the DOB job control. A checklist item marked "N/A" must have a recorded basis; it is not a substitute for the design applicant's scope determination.

### Mandatory code-vintage gate

Before using any checklist:

- Record the DOB job number, filing system (BIS or DOB NOW), job/work type, approval date, permit number/status, applicable Building Code, applicable NYCECC, and energy compliance path.
- Confirm the Building Code edition from the current approved filing and relevant PAAs. A public DOB export field such as `review_building_code` can corroborate the filing's vintage, but does not establish project-specific acceptance criteria. A dual-edition category label is not a code determination. Record the verification source and date; if unreconciled, label criteria as references only and do not determine conformance.
- Export or print the job's actual TR1/TR8 requirements from DOB NOW/BIS, including every PAA. Build the inspection matrix from that list, not from a blank historic form.
- The user-supplied `tr1_2008.pdf` is an old form for jobs filed before December 31, 2014. The current DOB forms page labels it "OLD." The August 2016 TR1 paper form is the later BIS form; DOB NOW displays current categories electronically.
- The user-supplied September 2016 TR8 is for 2016-code jobs. The May 2020 TR8 is the published form for 2020 NYCECC jobs.
- Complete applications filed on or before March 29, 2026 may continue under the 2020 NYCECC. Applications filed on or after March 30, 2026, and certain earlier incomplete/materially changed filings, are subject to the 2025 NYCECC. As of this guide's revision date, DOB's 2025-aligned progress-inspection rule and how-to guides are still marked "COMING SOON." For a 2025-code job, compare the job's DOB NOW requirements and approved drawings to the then-current DOB page before authorizing work or certifying an inspection.

Source: [NYC DOB Forms](https://www.nyc.gov/site/buildings/dob/forms.page), [NYC Energy Conservation Code](https://www.nyc.gov/site/buildings/codes/energy-conservation-code.page), [Buildings Bulletin 2026-005](https://www.nyc.gov/site/buildings/codes/building-bulletins-current.page).

## 2. Roles and non-negotiable controls

| Party | Critical responsibility |
|---|---|
| Owner | Retain the qualified/registered special or progress inspection agency. A contractor must not employ the special inspector for work the contractor performs. |
| Design applicant/RDP | Identify every required inspection and test, put project-specific criteria and hold points on the approved drawings, resolve deviations, and approve revised details/shop drawings in writing. |
| Permit holder/contractor | Give the inspection agency written notice at least 72 hours before special-inspection work begins; keep work exposed and accessible; provide approved drawings; correct discrepancies. |
| SIA director/progress inspector | Confirm category qualifications and scope before accepting responsibility; inspect independently; issue traceable reports; escalate discrepancies and hazards; certify only supported work. |
| Supplemental inspector | Work only within the qualifications and direct-supervision limits of 1 RCNY 101-06 or 101-07; identify the supervising RDP on the report. |

For 2022-code work, BC 1704.1.1.3 requires the permit holder to provide the written 72-hour notice and keep regulated work exposed. BC 1704.1.1.2 requires conformance reporting, discrepancy escalation, final reporting, and six-year record retention. See [2022 NYC Building Code Chapter 17](https://www.nyc.gov/assets/buildings/apps/pdf_viewer/viewer.html?file=2022BC_Chapter17_SpecialInspectionsWBwm.pdf&section=conscode_2022) and [1 RCNY 101-06](https://www.nyc.gov/assets/buildings/rules/1_RCNY_101-06.pdf).

## 3. Job file and naming standard

Create one controlled folder per DOB job:

```text
JOBNO_ADDRESS/
  00_ADMIN/       ownership, qualifications, notices, permits
  01_APPROVED/    stamped drawings, energy analysis, specifications
  02_SUBMITTALS/  accepted shop drawings, product data, test plans
  03_REPORTS/     issued visit reports, signed PDFs
  04_PHOTOS/      original date-stamped photographs
  05_TESTS/       laboratory and field test records
  06_DEFICIENCIES/open/ and /closed/
  06_DEFICIENCIES/internal/  controlled unresolved verification register
  07_CLOSEOUT/    final matrices, TR1/TR8/EN2, final report
```

File names: `JOBNO_YYYY-MM-DD_TR1-or-TR8_CATEGORY_VISIT##_STATUS.ext`. Never overwrite an issued report; issue a new revision with a reason and preserve the prior copy.

## 4. End-to-end job flow

### Gate 1 - Intake and responsibility, before permit/inspection

- [ ] Obtain the approved DOB drawings, specifications, energy analysis, current TR1/TR8 requirements, PAA history, permit, and relevant accepted submittals.
- [ ] Confirm code editions and the energy path (residential ECC, commercial ECC, or NYC ASHRAE 90.1).
- [ ] Confirm the agency and inspector are qualified for every accepted category; record SIA number, license, certifications, and supervisor.
- [ ] Resolve missing details before accepting the inspection. A code citation alone is not inspection criteria; drawings must describe the project-specific standard.
- [ ] Create an inspection matrix: category, exact drawing/detail/spec, lot/floor/area, frequency/sampling, hold point, inspector, and expected evidence.
- [ ] Initial/date responsibility in DOB NOW or the controlling paper form before permit issuance, as applicable.

Output: approved inspection plan and baseline matrix.

### Gate 2 - Look-ahead and hold-point scheduling

- [ ] Contractor sends written notice with category, location, quantity, planned date/time, and contact at least 72 hours before special-inspection work begins.
- [ ] Inspector checks whether prerequisite inspections/tests are complete and whether work will be visible and safely accessible.
- [ ] TR8 sampling plan is selected by the progress inspector. Unless Table I/II says otherwise, inspect at least 15% of the work and at least one of each unit type; document the population and the selected sample.
- [ ] Do not accept photographs alone as a replacement for a required site observation unless a current DOB-approved method expressly allows it.

Output: confirmed visit and documented sampling/hold point.

### Gate 3 - Field inspection

- [ ] Verify address/job/permit, current approved document revision, location, installed-work limits, installer, weather/conditions where relevant, and safe access.
- [ ] Observe before concealment. Record start/end time and every area sampled.
- [ ] Compare installed material, dimensions, spacing, connections, labels/listings, workmanship, and tests to the exact approved detail/specification.
- [ ] Take original date-stamped overview, location, detail/measurement, and label photos for each unique condition. Place a scale in measurement photos.
- [ ] Mark photo locations on a plan/key map. Avoid relying on repeated captions without a traceable location.
- [ ] Classify each observation: `CONFORMS`, `OPEN DISCREPANCY`, `CORRECTED DURING VISIT`, `NOT READY`, or `NOT OBSERVED`.

Output: complete field notes and evidence set.

### Gate 4 - Same-day disposition and report

- [ ] Tell the contractor immediately about discrepancies; notify the superintendent of construction when applicable. Notify the owner and RDP promptly enough for correction.
- [ ] Report an uncorrected condition hazardous to life, safety, or health immediately to DOB.
- [ ] Do not use "appears acceptable" or a general "cursory review" disclaimer to dilute a required certification. State the inspected extent and evidence instead.
- [ ] Issue one report for the visit using the template in this repository. Each finding must say what was observed, where, the acceptance basis, evidence, and disposition.
- [ ] Use the professional report and evidence protocol below. Keep a separate internal verification register; do not omit material limits or required discrepancy/hazard reporting from the report.
- [ ] Never write that a substitution "conforms" merely because its performance value is equal or better. If material, assembly, location, or design intent differs, log a discrepancy and obtain an approved revision/PAA or written RDP resolution permitted by code before closeout.

Output: signed/sealed report as required, distribution record, and updated matrix.

### Gate 5 - Correction and reinspection

- [ ] Give every discrepancy a unique ID, responsible party, required action, and due date.
- [ ] Require correction or an approved design change. Contractor correspondence alone does not revise approved documents.
- [ ] Reinspect the corrected condition at the needed stage; link new photos/tests and the closing RDP document.
- [ ] Do not close a discrepancy by deleting it. Record original finding, resolution, reinspection date, and closer.

Output: auditable closed-discrepancy package.

### Gate 6 - Phase submissions and closeout

- [ ] For 2020-code TR8 work, submit cumulative progress-inspection reports to `TR8inspections@buildings.nyc.gov` at the three BB 2025-003 milestones: before exterior-envelope enclosure; before gypsum board/interior finish after rough-in and sealing; and after mechanical/lighting installation before painting/finishes. Confirm whether DOB has superseded this schedule for a 2025-code job.
- [ ] Reconcile the matrix against the latest approved TR1/TR8, including PAAs. Every required item must be complete, formally transferred/withdrawn, or supported by an accepted partial report.
- [ ] Verify all discrepancies are corrected; testing and supplemental forms (for example TR2, TR3, TR4, TR5/TR5H, TR7, FEMA certificates) are complete where required.
- [ ] TR8: reconcile actual values with the last-approved energy analysis. If different, obtain the required approved/as-built analysis; do not sign EN2 when the as-built analysis fails the NYCECC.
- [ ] Complete the controlling DOB NOW technical report or paper TR1/TR8. Record the actual final-inspection date where the form requires it. Complete EN2 in addition to TR8.
- [ ] Issue the final report and freeze a six-year retention package containing native/original evidence, issued reports, matrices, qualifications, notices, tests, deficiencies, approvals, and filings.

Output: defensible completion certification and retained audit file.

Source: [DOB Progress Inspections page](https://www.nyc.gov/site/buildings/codes/progress-inspections.page), [Buildings Bulletin 2025-003](https://www.nyc.gov/assets/buildings/bldgs_bulletins/bb_2025-003.pdf), [TR1 instructions](https://www.nyc.gov/assets/buildings/pdf/tr1ins_2014.pdf), [TR8 instructions](https://www.nyc.gov/assets/buildings/pdf/tr8ins.pdf).

## 5. Minimum content of every inspection report

- Unique report number, revision/status, page numbering, and issue date.
- Project address, borough/block/lot, BIN, DOB job and permit numbers, work type, floors/areas.
- Inspection date, start/end time, weather/temperature when material/test sensitive.
- Agency/SIA number; inspector and supervisor names, roles, license/certification numbers.
- Inspection category exactly as filed; governing code edition and energy path.
- Approved documents reviewed: drawing/detail/specification numbers and revision/approval dates.
- Notice date and method; people present; inspected population and selected sample.
- Task performed and exact inspected extent, including exclusions and inaccessible/concealed work.
- Numbered findings with location, measured/observed condition, acceptance criterion, result, and photo/test references.
- Separate discrepancy table and disposition; do not hide exceptions in narrative.
- Photo log with original timestamp, floor/area, direction, subject, and key-map reference.
- Attachments: tests, product labels/data, accepted submittals, RDP resolutions, plan excerpts, key maps.
- Clear certification/status statement and signature/seal where required.

BB 2025-003 specifically calls for time, date, subject, a detailed assembly/equipment/test description, the verified drawing detail/specification, and date-stamped photo documentation of each unique TR8 condition.

### Issued report and evidence protocol

1. **Build the criteria matrix before disposition.** For each exact filed category, record the code edition and subsection, the incorporated standard edition and clause governing the item, NYC modifications when applicable, and the approved drawing/detail/specification or listed assembly, including approved revision and PAA. Set a discrete acceptance condition or identify the information needed to establish it. Do not apply the newest publisher edition by default.
2. **Make the observation narrow and traceable.** Give each finding a stable ID; give photographs and records their own IDs. Link the location, visible or measured condition, criterion, proof, and disposition. If the photo shows one checkable element, state the positive observation and its extent. Record date/clock evidence accurately: distinguish capture metadata, image overlay, sender date, and unverified time. Use measured values only when supported. Where there is no exact location, identify the visible landmark, note that the floor/grid is unverified, and do not assert field coverage.
3. **Separate evidence class from conclusion.** Use `PHOTO-OBSERVED` for a specific visible feature substantiated by an image, not for code-wide conformance. Use `CONFORMS` only when the approved criterion and actual inspection/test requirements are verified. An apparent issue is a verification item until substantiated. Use `NOT OBSERVED` for unverified work or required tests not observed; do not convert administrative portal status to either a field observation or test result. A photo review remains a photo review.
4. **Keep follow-up separate.** Use the [internal verification register](../templates/INTERNAL-FOLLOW-UP-REGISTER.csv) for missing plans/records, unresolved observations, owners, due dates, and closing evidence. It does not remove the requirement to state material reliance limits, actual discrepancies, safety conditions, or statutory notices in the report. When evidence arrives, re-evaluate and document closure; issue a new revision rather than changing previous issue records.
5. **Use professional issue controls.** Use [Flushing Engineering Service Company’s Word template](../templates/FLUSHING-INSPECTION-REPORT.docx): cover with preparer/date and issue control, Table of Contents, List of Figures, List of Tables, continuous folios, numbered sources, and appendices. Update Word fields and verify exported PDF pagination and links; check that no placeholders remain. Keep originals in the controlled job record. The licensed professional must approve, sign/seal when required, and authorize distribution/filing; preparer credit is not certification.
6. **Maintain independent format and code sources.** The [NYCEDC Inspection Guidelines Manual, §6.2](https://edc.nyc/sites/default/files/2019-10/NYCEDC-WFMMS-Inspection-Guidelines-Manual.pdf#page=134) is a structure benchmark (section/page indexing and figure/table registers). The [Philadelphia Special Inspection Daily Report, Exhibit A](https://business.phila.gov/media/ExhibitA_Special-Inspection-Daily-Report.pdf#page=1) is a format example for locations, tests, and corrections. Neither determines New York City code applicability. Refer separately to NYC DOB’s [special inspection report documentation guidance](https://www.nyc.gov/assets/buildings/pdf/chapter_17_special_inspections.pdf#page=59), the controlling code/rule, and approved job documents.

## 6. TR1 critical-item field checklist

Use only rows actually required on the job. The references below use 2022 BC section numbering where available; older jobs must use the section printed on their controlling form. The current DOB NOW category list is in the [Technical Reports Guide](https://www.nyc.gov/assets/buildings/pdf/dob_now_technical_reports.pdf).

### Structural steel, concrete, masonry, aluminum, and wood

| Filed item | Crucial checks and evidence | Typical hold point / primary reference |
|---|---|---|
| Structural steel - welding | Welder/WPS qualifications; base/filler metal; joint prep, fit-up, preheat, process; required NDT and repairs; member/connection location. | Before coating/concealment; BC 1705.2.1 and Ch. 22/AWS. |
| Structural steel - details | Grade/size/orientation; member and connection geometry; stiffeners, holes, copes, bearing, studs; approved shop-drawing revision. | During erection before concealment; BC 1705.2.2. |
| Structural steel - high-strength bolting | Bolt assembly/grade; storage; hole/fit-up; snug/pretension method; required verification/testing; final condition. | During bolting before concealment; BC 1705.2.3/RCSC. |
| Open-web steel joists/joist girders | Member marks/span; bearing; bridging sequence; field modifications; connections/welds; manufacturer documents. | During erection before loading/concealment; BC 1705.2.7. |
| Structural cold-formed steel | Member gauge/grade; spacing/orientation; screws/welds; tracks, bracing, blocking, splices, openings; approved shop drawings. | Before board/cladding; BC 1705.2.6. |
| Concrete - cast-in-place | Forms/reinforcement/cover, embeds, mix ticket, placement/consolidation, cold joints, curing, temperature, strength tests. | Before and during each pour; BC 1705.3 and Ch. 19/ACI 318. |
| Concrete - precast | Plant approval/certificates; member ID; bearing/erection; connections/grout/welds; damage and repairs. | Fabrication/erection before concealment; BC 1705.3. |
| Concrete - prestressed | Tendon/strand location and condition; stressing equipment/calibration, elongation/force; grouting; release/strength records. | During placement/stressing/grouting; BC 1705.3. |
| Concrete design mix (TR3) | Approved mix ID, proportions/materials, design strength/exposure, trial/history data; mix used matches TR3. | Before first pour and each mix change; BC 1905.3. |
| Concrete sampling/testing (TR2) | Lab qualifications; sample location/time; slump/air/temp; cylinder IDs, curing, chain of custody, breaks; failed-test resolution. | Each required placement; BC 1905.6. |
| Masonry | Unit/mortar/grout/reinforcement specs; layout, cells/cleanouts, laps/cover; anchors/ties; grout placement/lift; prisms/tests where required. | Before grouting and during placement; BC 1705.4/Ch. 21. |
| Aluminum construction | Alloy/temper; member/connection dimensions; bolts/welds and qualified procedures; corrosion separation; approved details. | Fabrication/erection before concealment; BC 1705.33/Ch. 20. |
| Wood - high-load diaphragms | Panel grade/orientation; blocked edges; fastener type/spacing/penetration; boundary/chord/collector connections. | Before finish/concealment; BC 1705.5.1. |
| Wood - metal-plate-connected trusses | Truss ID/layout; bearing; bracing; plate damage; no unapproved cuts/drilling; connections; truss submittal. | Erection before concealment/loading; BC 1705.5.2. |
| Wood - prefabricated I-joists | Series/depth/layout; bearing and squash/blocking; holes per manufacturer; hangers; no cuts/notches/damage. | Before ceiling/floor concealment; BC 1705.5.3. |
| Wood - seismic resistance | Shear-wall/diaphragm materials and nailing; chords/collectors; hold-downs/anchors; load-path continuity. | Before concealment; BC 1705.5.5. |
| Type IV CLT/SCL construction | Product/grade/layup IDs; panels/members and connections; protection, moisture condition, penetrations, required adhesives. | Delivery, erection, and before concealment; BC 1705.5.6. |
| Prefabricated parallel-chord wood trusses | Product ID/listing; layout/bearing/bracing; connectors; field alteration/damage and approved repair. | Erection before concealment; BC 1705.1.1 and BB 2012-004. |

### Soils, foundations, excavation, and adjacent structures

| Filed item | Crucial checks and evidence | Typical hold point / primary reference |
|---|---|---|
| Subgrade inspection | Bearing soil/rock matches geotechnical report; elevation; proof-roll/soft spots; groundwater; footing base clean and undisturbed. | Before mud slab/reinforcement/concrete; BC 1705.6. |
| Fill placement/in-place density | Approved material and lab proctor; lift thickness/moisture/compaction method; density tests and locations; unsuitable material removal. | Each lift before next lift; BC 1705.6. |
| Subsurface investigations (TR4) | Boring/test-pit locations/depths; strata, samples, groundwater, refusal; logs and geotechnical interpretation match report. | During investigation; BC 1705.6 and TR4. |
| Deep foundation elements (TR5) | Element ID/location/plumbness; size/material; installation depth/criteria, hammer/torque/drilling records; splices; integrity/load tests; cutoff. | Continuous/periodic as required during installation; BC 1705.7. |
| Prestressed rock/soil anchors | Hole/location/angle/depth; tendon/grout; free/bond length; test equipment/calibration; proof/performance results; lock-off. | Installation, grouting, testing; BC 1705.8.1. |
| Helical pile foundations (TR5H) | Pile/helix ID; location/plumbness; shaft extensions/couplings; installation torque/depth; capacity correlation; bracket/cutoff. | During each installation; BC 1705.9 and BB 2014-020. |
| Vertical masonry foundation elements | Unit/grout/rebar; diameter/geometry; depth/bearing; alignment; tremie/placement; continuity to cap. | During excavation and placement; BC 1705.19. |
| Excavation sheeting/shoring/bracing | Approved SOE sequence; member sizes/spacing/installation; anchors/bracing/preload; excavation depth; movement/water; daily condition. | Before and during excavation; BC 1705.25.3. |
| Underpinning/alternate support | Preconstruction survey; sequence and pit limits; bearing/transfer; reinforcement/concrete; preload; monitoring and movement triggers. | Each pit/transfer before advancing; BC 1705.25.4 and 1817. |
| Structural stability - alterations | Existing conditions; temporary support and sequence; load path during cuts/removals; monitoring; unanticipated conditions. | Before and throughout alteration; BC 1705.25.1. |
| Construction operations influencing adjacent structures | Preconstruction conditions; protection/monitoring; vibration/movement; excavation/dewatering effects; trigger/action records. | Before and throughout influencing operations; BC 1705.25.2. |
| Demolition | Approved sequence; required bracing/protection; structural stability; equipment/debris loads; adjoining-property conditions; mechanical method limits. | Before and during each stage; BC 1705.25.5.1. |
| Raising/moving a building | Structure condition; temporary support/jacking plan; synchronized lift/move; route/foundation; bracing and final bearing/anchorage. | Before and continuously during lift/move; BC 1705.25.6. |

### Building envelope, fire/life safety, mechanical, and piping

| Filed item | Crucial checks and evidence | Typical hold point / primary reference |
|---|---|---|
| Wall panels, curtain walls, veneers | Approved anchors/ties/inserts; spacing/edge distance; welds/bolts; support/slip joints; sealants/flashing; required tests. | Anchor installation and before concealment; BC 1705.20. |
| Combustible exterior wall coverings | Approved/listed assembly; substrate, WRB/air gaps; attachment/fireblocking; height/area and separation details. | Before covering/concealment; BC 1705.16. |
| EIFS | Approved system/manufacturer; substrate; adhesive/fasteners; insulation joints; mesh/base coat; flashings/sealants; drainage. | Substrate and each layer before covering; 2014 BC 1704.13 and manufacturer. |
| Sprayed fire-resistant materials | Substrate/ambient conditions; product and mixing; thickness/density/cohesion-adhesion; coverage and repairs; test locations. | During application and before enclosure; BC 1705.14/AWCI. |
| Mastic/intumescent fire-resistant coatings | Listed system/product; substrate/primer compatibility; ambient conditions; wet/dry thickness; adhesion; repairs/topcoat. | Each coat before concealment; BC 1705.15/AWCI. |
| Fire-resistant penetrations and joints | Listed system number; rated assembly and penetrant/joint type; annular space, backing/fill/depth; labels and continuity. | Before ceiling/wall closure; BC 1705.17/Ch. 7. |
| Luminous exit path markings (TR7) | Required locations/continuity; listed product; mounting height/width; obstacles/doors/stairs/handrails; charging and luminance test. | After installation before sign-off; BC 1705.35, 1025.8 and TR7. |
| Smoke control systems testing | Approved rational analysis/sequences; devices and fans; pressure/airflow; alarm interfaces; emergency power; integrated test results. | Functional/acceptance testing; BC 1705.18/909. |
| Mechanical systems | Equipment/duct/piping installation; seismic/supports; clearances/combustion air; controls; tests/balancing; approved documents. | Rough-in and functional test; BC 1705.21 and Mechanical Code. |
| Fuel-oil storage/piping | Listed tank/equipment; location/clearance; supports/protection; piping/joints/valves; fill/vent/overflow; pressure/leak tests. | Before concealment and during tests; BC 1705.22. |
| High-pressure steam/hot-water piping welding | Welder/WPS qualifications; material/joint prep; fit-up/preheat; weld/NDT records; supports/expansion; pressure test. | During welding and testing; BC 1705.23. |
| High-pressure fuel-gas piping welding | Welder/WPS qualifications; material/joints; NDT; valves/supports; purge and pressure test; protection. | During welding and before service; BC 1705.24. |
| Sprinkler systems | Approved layout/hydraulics; pipe/heads/spacing; hangers/seismic; valves/FDC; obstruction/clearance; hydrostatic/flow tests. | Rough-in before concealment and acceptance test; BC 1705.29. |
| Standpipe systems | Class/size/zone; risers/outlets/valves; supports; FDC/pumps; pressure/flow and hydrostatic tests; signage. | Rough-in and acceptance test; BC 1705.30. |
| Heating systems | Equipment rating/listing; clearances/combustion/venting; piping/ducts; safety/operating controls; startup and tests. | Rough-in and functional test; BC 1705.31. |
| Chimneys and vents | Listed materials; sizing/height/termination; clearances; supports/joints; cleanouts; liner; draft/leak test where required. | Before enclosure and final connection; BC 1705.32. |
| Emergency/standby power systems | Equipment/listing; fuel; conductors/transfer equipment; ventilation/exhaust; controls/alarms; load-bank and transfer tests. | Installation and integrated testing; BC 1705.36/Ch. 27. |
| Exhaust/vent systems in plenums and ducts | Approved/listed system; materials; routing/clearances; fire/smoke dampers; shaft/duct penetrations; exhaust discharge. | Rough-in before closure; BC 1705.39. |
| Post-installed anchors | Approved product; base material/strength; location/diameter/depth/spacing/edge distance; hole cleaning; adhesive lot/temp/cure; torque/proof test. | During installation before concealment/loading; BC 1705.37. |
| Post-installed anchors in masonry | Same anchor controls plus masonry/unit/grout condition and approved masonry-specific evaluation/report. | During installation; BC 1705.1.1 and BB 2016-005. |
| Alternative materials / OTCR bulletin | Exact bulletin/evaluation and limits; product ID; substrate, installation and QA tests; required manufacturer/agency evidence. | At specified stages in the bulletin; BC 1705.1.1. |

### Site systems, flood, seismic, plumbing, and special products

| Filed item | Crucial checks and evidence | Typical hold point / primary reference |
|---|---|---|
| Flood-zone compliance | Design flood elevations; lowest floor/equipment; flood openings; anchorage; materials; utilities; FEMA elevation/dry-floodproofing certificates. | Foundation/enclosure and final survey; BC 1705.34/Appendix G. |
| Private stormwater disposal/detention installation | Approved location/elevations/capacity; excavation/soil; stone/filter fabric; tank/piping/orifices; overflow/access; testing/as-built survey. | Before backfill and final test; BC 1705.27.2. |
| Stormwater percolation test | Test location/depth and soil prep; saturation; measured drop/time; groundwater/rock; calculation and design consistency. | Before system design/installation; BC 1705.27.1.2. |
| Private sewage disposal installation | Approved layout/elevations; tank/distribution components; soil/base; pipe slope; setbacks; access; leak/flow test and as-built. | Before backfill; BC 1705.28. |
| Seismic designated systems | Component certification; anchorage/bracing; clearances; distribution restraints; installation per approved seismic design. | Before concealment/operation; BC 1705.12.1. |
| Seismic access floors | Pedestal/stringer system; anchorage/bracing; panel/cutout details; equipment attachment and clearances. | Before concealment/use; BC 1705.12.2. |
| Seismic MEP/electrical components | Required component anchorage; bracing of piping/duct/trays; flex joints/clearances; special certification. | Rough-in before closure; BC 1705.12.3. |
| Seismic storage racks | Rack configuration/load plaques; anchors/base plates; bracing/connections; rack deviations/damage. | Erection before loading; BC 1705.12.4. |
| Seismic isolation systems | Isolator type/location; tests/certificates; installation/alignment; moat/clearances; restraints, utilities, and final survey. | Fabrication, installation, and final; BC 1705.12.5. |
| Non-potable water systems | Approved/listed materials; separation/cross-connection control; color/labels; storage/treatment; disinfection/testing; commissioning. | Rough-in before concealment and functional test; BC 1705.38. |
| CPVC water-recycling piping | Approved product/bulletin; correct solvent/joints; supports/expansion; fire-rating interactions; labeling and pressure test. | Rough-in before concealment; BC 1705.1.1/BB 2011-021. |
| Polypropylene piping | Approved product/bulletin; fusion/joint equipment/operator; supports/expansion; penetrations; pressure/leak tests. | During joining and before concealment; BC 1705.1.1/BB 2015-020. |
| Tenant protection plan compliance | Current approved TPP onsite; egress, fire safety, dust/noise, utilities, temporary protections, occupied-area controls; logs and changing conditions. | Before work and throughout occupied construction; BC 1705.26. |
| Adhesive-based solar pedestal bonding | Approved bulletin/system; roof/substrate prep; adhesive lot/temperature/cure; pedestal layout/bond area; pull tests and roofing compatibility. | During bonding before loading; BC 1705.1.1/BB 2025-010. |

### TR1 progress-inspection categories

| Filed item | Crucial checks and evidence | Hold point / reference |
|---|---|---|
| Preliminary | Permit and approved documents onsite; site/lot/work limits; existing conditions; required safeguards and prerequisite filings. | Before substantive work; AC 28-116.2.1, BC 110.2. |
| Footing and foundation | Excavation/elevations; soil and footing size; rebar/anchors; foundation geometry/dampproofing/drainage; approved survey. | Before pour/backfill; BC 110.3.1. |
| Lowest floor elevation | Licensed survey/FEMA certificate; datum/benchmark; lowest-floor and equipment elevations; floodproofing/openings match approved design. | At foundation and before sign-off; BC 110.3.2. |
| Structural wood frame | Member sizes/spacing; bearing; headers; bracing/shear; connectors; fireblocking; no unapproved cuts/holes. | Before concealment; BC 110.3.3. |
| Fire-resistance-rated construction | Rated assemblies; continuity; board layers/fasteners/joints; shafts; opening protection; penetrations/joints accepted. | Before concealment and final; BC 110.3.4. |
| Energy Code compliance (TR8) | Complete all applicable TR8 rows below and reconcile EN2/as-built energy analysis. | During work and before sign-off; BC 110.3.5. |
| Public assembly emergency lighting | Fixture locations/illumination; independent/emergency source; transfer and duration test; egress coverage. | Functional test before occupancy; AC 28-116.2.2. |
| Final | Entire permitted scope substantially conforms; required inspections/tests complete; safety/egress/accessibility/fire protection operational; open items explicitly reported. | Actual final inspection; BC 110.5/AC 28-116. |

### Legacy 2008 TR1 crosswalk

The linked 2008 form contains names that were split, renamed, or removed from later paper forms. For a 2008-code job, keep the filed legacy label and apply its governing approved documents/code. Do not silently replace it with a current label.

| Legacy filed item | Critical treatment |
|---|---|
| Fire alarm test | Verify the approved sequence/matrix; device type/location/address; audibility/visibility; initiating, notification, supervisory and trouble functions; elevator/HVAC/door/fire-protection interfaces; primary/secondary power and complete acceptance-test record. |
| Photoluminescent exit path markings | Use the luminous-exit-path/TR7 checklist, but retain the exact legacy form label and applicable 2008 BC/1 RCNY criteria. |
| Structural steel - erection and bolting | Apply both the structural-steel-details and high-strength-bolting rows; include temporary stability/erection sequence where required. |
| Wood - off-site fabrication of structural elements | Verify approved fabricator status or required in-plant inspection, quality-control procedures, product/member IDs, approved shop drawings, certificates, and field receipt/installation. |
| Soils - site preparation | Apply the subgrade row plus clearing/stripping, proofing, removal of unsuitable material, dewatering, and approved preparation limits. |
| Pier foundations | Verify location/diameter/depth/bearing, casing/slurry, reinforcement, concrete placement, integrity/load tests, cutoff and connection to cap; use the filed 2008 BC 1704.9 criteria. |
| Mechanical demolition | Apply the demolition row, emphasizing mechanical-method limits, equipment/debris loads, vibration, stability, adjoining-property protection, and approved sequence. |
| Site storm drainage disposal/detention and septic systems | Use the applicable stormwater/percolation or private-sewage rows; keep installation and percolation tests as separate filed items. |
| Firestop, draftstop, and fireblock systems | Use the fire-resistant-penetrations/joints row for listed penetration/joint systems and separately verify combustible-construction fireblocking/draftstopping locations, materials, continuity, annular/void limits, and concealment hold points. |
| Aluminum welding | Apply the aluminum-construction row with approved aluminum WPS/welder qualifications, alloy/filler compatibility, fit-up, cleaning, weld inspection/NDT, and repairs. |
| Concrete test cylinders / concrete design mix | Close through the controlling TR2/TR3 and the corresponding concrete sampling/testing and design-mix rows. |

## 7. TR8 critical-item field checklist

This list matches the May 2020 TR8 and includes the equivalent September 2016 items. Item numbering can differ by residential (`I`) and commercial (`II`) tables. Use the exact row and criteria on the governing rule/drawings.

### Envelope

| TR8 item | Crucial checks and evidence | Hold point |
|---|---|---|
| A1 Protection of exposed foundation insulation | Product/R-value and location; continuous coverage; approved protective facing/coating; damage, termination, and above-grade exposure. | Before backfill/concealment. |
| A2 Insulation placement and R-values | Each envelope assembly/location; product label and thickness; cavity fill without gaps/compression/voids; continuous insulation; thermal bridges and junction continuity. | Before exterior/interior closure. |
| A3 Fenestration/door U-factor and product ratings | NFRC or approved label/model; U-factor, SHGC where applicable, door rating; unit type/count/location match schedule; label photo legible. | Labels retained until inspection; before trim obscures installation. |
| A4 Fenestration air leakage | Approved product/test rating; perimeter air seal continuity; operable-unit weatherstripping; field test when specified and complete result. | Before interior trim/closure. |
| A5 Fenestration areas | Measure/count windows, doors, skylights; compare glazed and wall/roof areas and orientation to approved energy analysis. | After openings framed and units installed. |
| A6 Air barrier visual inspection | Approved air-barrier material/assembly; continuous plane at joints, transitions, openings, penetrations and roof/foundation; substrate/fasteners/sealants. | Each layer before cladding/board. |
| A7 Air barrier testing | Approved test standard, calibrated equipment, conditioned volume/enclosure setup; leakage result against criterion; diagnostics and retest after sealing. | Enclosure complete but accessible for correction. |
| A8 Air barrier continuity plan testing/inspection | Approved continuity plan; each unique seam/joint and transition; test method/result; deficiency map and closure evidence. | Before concealment of each unique condition. |
| A8 Loading dock weather seals (2016 commercial) | Dock-door perimeter/head/sill seals, compression/contact and continuity; product/installation matches approved detail; inspect operation and visible gaps. | Door installation before final finishes. |
| A9 Vestibules (2016 commercial) | Required doors/geometry; self-closing operation; separation and weather seals; approved exception where omitted. | Door installation/final. |

### Mechanical and service water heating

| TR8 item | Crucial checks and evidence | Hold point |
|---|---|---|
| B1 Fireplaces | Listed tight-fitting doors/dampers; combustion-air provisions; controls/seals and approved type/location. | Rough-in and final. |
| B2 Residential ventilation/air distribution | Fan/ERV/HRV make/model/efficiency; duct size/routing/sealing; controls; measured ventilation flow and balancing. | Rough-in before closure and startup. |
| B2 Commercial shutoff dampers | Outdoor-air/exhaust dampers present; approved leakage class; motorized shutoff and controls/interlocks operate. | Rough-in and functional test. |
| B3 HVAC-R/service-water-heating equipment | Make/model/quantity/capacity; efficiency/performance certification; heat-recovery features; installed location matches schedule. | Delivery/installation before labels are obscured. |
| B4 HVAC-R/service-water-heating controls | Setpoints, thermostats, zoning, reset, economizer, scheduling, optimum start, hot-water controls; functional test and sequences. | Controls complete and commissioned. |
| B5 HVAC-R/service-water piping design/insulation | Pipe sizes/routing; insulation material/thickness/continuity; valves/fittings; vapor barrier; circulation/heat trace controls. | Before ceiling/wall closure. |
| B6 Duct leakage, insulation, and design | Duct sizes/routing; seal class; insulation R-value and vapor barrier; leakage-test population/setup/results; damper/access. | Rough-in and before concealment. |

### Lighting, power, and closeout information

| TR8 item | Crucial checks and evidence | Hold point |
|---|---|---|
| C1 Metering/electrical energy consumption | Required meters/submeters by system/load/tenant; CTs and data acquisition; labeling; display/communication and functional verification. | Electrical rough-in and startup. |
| C2 Lighting in dwelling units | High-efficacy fixture/lamp percentage or required controls; fixture count/type/locations; permanently installed lighting only. | Fixtures installed before final. |
| C2/C3 Interior lighting power | Fixture schedule/model/watts/quantity by space; installed LPD calculation; allowances and exempt loads documented. | Fixture rough-in/final. |
| C4 Exterior lighting power | Fixture model/watts/quantity and zone; total allowance; facade/landscape controls and exempt loads documented. | Exterior lighting complete. |
| C5 Lighting controls | Occupancy/vacancy sensors, time switches, daylight zones, multilevel controls, manual controls; placement, settings, sequences, and functional tests. | Controls commissioned before finishes/final. |
| C6/C7 Electrical motors and elevators | Motor HP/type/efficiency; VFD where required; elevator cab lighting/ventilation controls and standby mode; nameplate and functional evidence. | Equipment installed and operational. |
| D1 Maintenance information | Owner receives equipment manuals, controls sequences, setpoints, balancing/commissioning reports, and maintenance instructions; transmittal/acknowledgment. | Before sign-off. |
| D2 Permanent certificate | Posted certificate is complete, durable, legible, at approved location, and matches installed envelope/equipment values. | Final. |
| D3 EV service equipment requirements (2020) | Required spaces/count/capacity; raceway/conduit, panel capacity, overcurrent/branch circuit or EVSE; markings and location. | Rough-in before concealment and final. |
| D3 Solar-ready requirements (2016) | Solar-ready zone area/location; structural loads; pathways/shafts, reserved electrical/plumbing space; roof obstructions and documentation. | Roof rough-in and final. |

The progress inspector, not the contractor, selects the sample. Record the denominator, sampled units/locations, and why the sample satisfies the applicable table. Source: [1 RCNY 5000-01](https://www.nyc.gov/assets/buildings/rules/1_RCNY_5000-01.pdf) and [DOB Progress Inspections](https://www.nyc.gov/site/buildings/codes/progress-inspections.page).

## 8. Report-writing lessons from the supplied TR8 example

Retain these useful features:

- A one-page project/inspection summary and a grid identifying the TR8 categories inspected.
- A short task statement followed by numbered observations tied to exact drawings.
- Annotated photographs with floor/area labels.
- Product documentation, photo-location plans, and approved-plan excerpts as appendices.

Strengthen future reports as follows:

- State the inspected population and sample; do not say only "cursory review."
- Use original date-stamped photos and identify every unique condition, as BB 2025-003 requires.
- Separate conforming work from deviations. In the example, several spray-foam assemblies differed from the approved fiberglass design. A higher R-value does not itself authorize a product/assembly substitution; keep those items open until the approved drawings/energy analysis are revised or the RDP provides a code-permitted resolution.
- Keep status consistent. The example narrative says roof insulation was installed, while one photo shows material merely delivered. Delivery evidence cannot support installation certification.
- Avoid ambiguous directives such as "Update the specified..." State who must act, the required approved document, and whether reinspection is needed.
- Correct captions and terminology before sealing (for example, "foam," not "form" insulation; use the exact filed label, "progress inspection," not "special inspection" for TR8).

## 9. Final certification quality-control check

- [ ] Correct job, code editions, approved revisions, and latest PAA.
- [ ] Agency/inspector qualified for every certified category; ownership/conflict rules satisfied.
- [ ] Every required TR1/TR8 item appears in the matrix; no silent omissions.
- [ ] Required sampling/frequency and each unit type are documented.
- [ ] Every finding identifies location, exact criterion, result, and traceable evidence. PHOTO-OBSERVED findings cannot imply category-wide conformance.
- [ ] Separate case-specific follow-up register updated; all material limitations remain in the formal report. Cover, contents, figure/table lists, page numbers and references match the final export.
- [ ] No report certifies unobserved, concealed, delivered-only, or contractor-reported work as installed.
- [ ] All substitutions/deviations have approved resolution and, when required, reinspection.
- [ ] All discrepancies are closed or explicitly included in an allowed partial/exception report.
- [ ] Supplementary forms/tests and FEMA/commissioning documents are complete when applicable.
- [ ] TR8 actual values reconcile with the last-approved or professionally certified compliant as-built energy analysis; EN2 is complete.
- [ ] Form initials/dates, completion statement, signature, seal, and actual final-inspection date are correct.
- [ ] Report and evidence package is readable, internally consistent, issued, distributed, and retained for six years.

## 10. Primary official references

- [NYC DOB Technical Forms](https://www.nyc.gov/site/buildings/dob/forms.page)
- [DOB NOW Technical Reports Guide, updated November 2025](https://www.nyc.gov/assets/buildings/pdf/dob_now_technical_reports.pdf)
- [2022 NYC Building Code Chapter 17](https://www.nyc.gov/assets/buildings/apps/pdf_viewer/viewer.html?file=2022BC_Chapter17_SpecialInspectionsWBwm.pdf&section=conscode_2022)
- [1 RCNY 101-06, Special Inspection Agencies](https://www.nyc.gov/assets/buildings/rules/1_RCNY_101-06.pdf)
- [1 RCNY 5000-01, Energy Code compliance/progress inspections (2020-aligned published rule)](https://www.nyc.gov/assets/buildings/rules/1_RCNY_5000-01.pdf)
- [DOB Energy Code and 2025 transition page](https://www.nyc.gov/site/buildings/codes/energy-conservation-code.page)
- [DOB Progress Inspections page](https://www.nyc.gov/site/buildings/codes/progress-inspections.page)
- [Buildings Bulletin 2025-003, TR8 report content and phase schedule](https://www.nyc.gov/assets/buildings/bldgs_bulletins/bb_2025-003.pdf)
- [Current May 2020 TR8 form](https://www.nyc.gov/assets/buildings/pdf/tr8.pdf) and [instructions](https://www.nyc.gov/assets/buildings/pdf/tr8ins.pdf)
- [August 2016 TR1 form](https://www.nyc.gov/assets/buildings/pdf/tr1_2014.pdf) and [instructions](https://www.nyc.gov/assets/buildings/pdf/tr1ins_2014.pdf)
- [User-linked legacy 2008 TR1](https://www.nyc.gov/assets/buildings/pdf/tr1_2008.pdf) and [legacy 2016 TR8](https://www.nyc.gov/assets/buildings/pdf/tr8_0916.pdf)

Check these sources again at the start of every new job. DOB forms, filing workflows, and Energy Code implementation guidance change.
