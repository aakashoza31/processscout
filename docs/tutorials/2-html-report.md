# 2. The HTML report

*About 1 minute.*

```bash
processscout check examples/bracket.py mounting_block --html bracket.html
```

Open `bracket.html` in any browser. It is one file with no internet needed. It shows the same
report as the terminal, with a 3D view of the part. Click a problem in the list and the faces it
covers turn red; drag to turn the part, scroll to zoom.

[Open the example report](../examples/bracket_report.html)

![HTML report](../img/html_report.png)

Add `--json report.json` to keep every number (measurements, all processes, every problem and its
candidate lines) for your own scripts.
