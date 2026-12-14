"""Hand-check sheet: N random built parts with render + ProcessScout's verdict (PDF),
and a spreadsheet to record agree / disagree and the checker's own process choice."""
import io
import json
import os
import random
import sys

import pyarrow.parquet as pq
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
from processscout.rules import LABEL  # noqa: E402

N, SEED = 50, 2026
PARQUET = os.environ.get("S3D_PARQUET", "validation-00000-of-00001.parquet")  # Sand3D-CAD validation split
RESULTS = os.path.join(ROOT, "experiments", "out_dataset", "val.jsonl")
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "experiments", "handcheck")
ROUTE = {"conventional_as_is": "can be made as-is", "after_edits": "needs edits", "am_only": "3D printing only",
         "no_route": "no route", "check_units": "check units", "out_of_scope": "out of scope"}


def label(p):
    return LABEL.get(p, p or "none")


def main():
    os.makedirs(OUT, exist_ok=True)
    res = [json.loads(l) for l in open(RESULTS)]
    pool = [(r, r["parts"][0]) for r in res if len(r["parts"]) == 1]
    random.Random(SEED).shuffle(pool)
    pick = pool[:N]
    renders = pq.read_table(PARQUET, columns=["id", "render"]).to_pandas().set_index("id")
    try:
        font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 15)
        small = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 13)
    except OSError:
        font = small = ImageFont.load_default()
    pages, rows = [], []
    W, H, cols, per = 380, 430, 3, 6
    for start in range(0, len(pick), per):
        page = Image.new("RGB", (W * cols, H * 2 + 40), "white")
        d = ImageDraw.Draw(page)
        d.text((12, 10), "Sand3D CAD hand check: does the tool's process make sense? (record answers in the spreadsheet)",
               fill="black", font=small)
        for k, (r, p) in enumerate(pick[start:start + per]):
            i = start + k + 1
            im = Image.open(io.BytesIO(renders.loc[r["id"], "render"]["bytes"])).convert("RGB").resize((340, 340))
            x, y = (k % cols) * W + 20, (k // cols) * H + 40
            page.paste(im, (x, y))
            bb = " x ".join(f"{b:.0f}" for b in p["bbox"])
            d.text((x, y + 344), f"#{i}  {p['name'][:26]}", fill="black", font=font)
            d.text((x, y + 364), f"Tool: {label(p['top'])}  ({ROUTE.get(p['route'], p['route'])})", fill="black",
                   font=small)
            d.text((x, y + 382), f"Also feasible: {', '.join(label(q) for q in p['feasible'][1:3]) or '-'}",
                   fill="#444444", font=small)
            d.text((x, y + 400), f"Size {bb} mm", fill="#444444", font=small)
            rows.append([i, r["id"], p["name"], label(p["top"]), ROUTE.get(p["route"], p["route"]),
                         ", ".join(label(q) for q in p["feasible"][:3]), bb])
        pages.append(page)
    pdf = os.path.join(OUT, "sand3d_handcheck_parts.pdf")
    pages[0].save(pdf, save_all=True, append_images=pages[1:], resolution=110)

    from openpyxl import Workbook
    from openpyxl.styles import Alignment, Font, PatternFill
    from openpyxl.worksheet.datavalidation import DataValidation
    wb = Workbook()
    ws = wb.active
    ws.title = "Hand check"
    head = ["#", "Part id", "Name", "Tool's process", "Tool's verdict", "Tool's top 3 feasible", "Size (mm)",
            "Agree with tool? (Yes / No / Unsure)", "Your process (if No)", "Notes"]
    ws.append(head)
    for row in rows:
        ws.append(row + ["", "", ""])
    for c in ws[1]:
        c.font = Font(bold=True)
        c.fill = PatternFill("solid", fgColor="E7F1FB")
        c.alignment = Alignment(wrap_text=True, vertical="top")
    widths = [5, 46, 26, 18, 20, 40, 18, 22, 22, 30]
    for col, w in zip("ABCDEFGHIJ", widths):
        ws.column_dimensions[col].width = w
    dv = DataValidation(type="list", formula1='"Yes,No,Unsure"', allow_blank=True)
    ws.add_data_validation(dv)
    dv.add(f"H2:H{len(rows) + 1}")
    procs = ",".join(LABEL[p] for p in LABEL)
    dv2 = DataValidation(type="list", formula1=f'"{procs},Other"', allow_blank=True)
    ws.add_data_validation(dv2)
    dv2.add(f"I2:I{len(rows) + 1}")
    ws.freeze_panes = "A2"
    s = wb.create_sheet("Summary")
    n = len(rows) + 1
    s.append(["Parts checked", f'=COUNTA(\'Hand check\'!H2:H{n})'])
    s.append(["Agree", f'=COUNTIF(\'Hand check\'!H2:H{n},"Yes")'])
    s.append(["Disagree", f'=COUNTIF(\'Hand check\'!H2:H{n},"No")'])
    s.append(["Unsure", f'=COUNTIF(\'Hand check\'!H2:H{n},"Unsure")'])
    s.append(["Agreement (of Yes + No)", '=IF(B2+B3=0,"",B2/(B2+B3))'])
    s["B5"].number_format = "0%"
    s.column_dimensions["A"].width = 26
    xlsx = os.path.join(OUT, "sand3d_handcheck_sheet.xlsx")
    wb.save(xlsx)
    print(pdf, xlsx, len(rows))


if __name__ == "__main__":
    main()
