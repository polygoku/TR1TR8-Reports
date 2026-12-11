# NYC TR1/TR8 Inspection Reports

Field workflow, critical inspection checklists, and report templates for NYC Department of Buildings TR1 special/progress inspections and TR8 Energy Code progress inspections.

## Start here

1. Read [the inspection workflow and field guide](docs/TR1-TR8-INSPECTION-WORKFLOW.md).
2. Copy the [editable Flushing Engineering Service Company report template](templates/FLUSHING-INSPECTION-REPORT.docx) to the controlled project folder. Use the [field report content checklist](templates/FIELD-INSPECTION-REPORT.md) and refresh the contents, figure and table fields in Word before verifying the final PDF.
3. Keep the [inspection tracker](templates/INSPECTION-TRACKER.csv) and separate [internal follow-up register](templates/INTERNAL-FOLLOW-UP-REGISTER.csv) with the job. Enter only supported observations in the report and identify material limits; track missing verification separately.
4. If the blank Word template needs to be regenerated, install the dependencies in [tools/requirements.txt](tools/requirements.txt) and run `python tools/build_report_template.py`. Review the generated draft before issue; the tool never certifies or seals a report.

Keep project records, photographs and signed/sealed reports out of this public repository.

The workflow is based on the NYC DOB forms, rules, current DOB NOW technical-report guidance, and the supplied 59 Prescott Avenue TR8 report example. It is a quality-control aid, not a substitute for the approved construction documents, the code edition governing a particular job, the registered design professional's judgment, or DOB instructions.
