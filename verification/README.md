# Verification

Every number printed in the paper is produced by the notebook and
written to `../results/manuscript_numbers.json`. None is transcribed
by hand. `audit.py` checks this: it extracts every numeric token
from the manuscript and fails if any one of them cannot be traced to
the manifest or to an explicit allow-list of quantities that do not
come from the run (section numbers, years, citation page ranges,
dataset facts quoted from the source publication, and pre-specified
constants).

```bash
pip install python-docx
python audit.py /path/to/manuscript.docx \
       ../results/manuscript_numbers.json
```

`audit_report.txt` records the result of that check on the submitted
manuscript.
