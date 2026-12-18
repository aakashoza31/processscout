"""Render the HTML report of the held-out flywheel defect and save paper/figs/html_report.png."""
import os
import subprocess
import sys

from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
out = "/tmp/flywheel_report.html"
subprocess.run([sys.executable, "-m", "processscout.cli", "check", "validation/heldout.py",
                "flywheel_thin_web_defect", "--html", out], cwd=ROOT, check=True, capture_output=True)
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 1250, "height": 760}, device_scale_factor=2)
    pg.goto("file://" + out)
    pg.wait_for_timeout(1500)
    pg.click("li.click >> nth=0")
    pg.wait_for_timeout(1500)
    pg.screenshot(path=os.path.join(ROOT, "paper", "figs", "html_report.png"))
    b.close()
print("saved")
