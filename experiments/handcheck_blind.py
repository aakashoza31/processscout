"""Blind hand-check pack: the same 50 parts as handcheck.py (seed 2026), shown WITHOUT the
tool's answers, so the engineer's labels are not anchored on them. The tool's answers are
written to a separate key file that is compared only after the labels are returned."""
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


def main(out_user, out_key):
    res = [json.loads(l) for l in open(RESULTS)]
    pool = [(r, r["parts"][0]) for r in res if len(r["parts"]) == 1]
    random.Random(SEED).shuffle(pool)
    pick = pool[:N]
    renders = pq.read_table(PARQUET, columns=["id", "render"]).to_pandas().set_index("id")
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 16)
    small = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 13)
    pages, rows, key = [], [], []
    W, H, cols, per = 380, 400, 3, 6
    for start in range(0, len(pick), per):
        page = Image.new("RGB", (W * cols, H * 2 + 40), "white")
        d = ImageDraw.Draw(page)
        d.text((12, 10), "Sand3D CAD blind check: how would you make each part? Record answers in the spreadsheet.",
               fill="black", font=small)
        for k, (r, p) in enumerate(pick[start:start + per]):
            i = start + k + 1
            im = Image.open(io.BytesIO(renders.loc[r["id"], "render"]["bytes"])).convert("RGB").resize((340, 340))
            x, y = (k % cols) * W + 20, (k // cols) * H + 40
            page.paste(im, (x, y))
            bb = " x ".join(f"{b:.0f}" if b >= 10 else f"{b:.1f}" for b in p["bbox"])
            d.text((x, y + 344), f"#{i}   size {bb} mm", fill="black", font=font)
            rows.append([i, r["id"], bb])
            key.append(dict(n=i, id=r["id"], name=p["name"], top=p["top"], route=p["route"],
                            feasible=p["feasible"], after_edits=p["after_edits"]))
        pages.append(page)
    os.makedirs(out_user, exist_ok=True)
    os.makedirs(os.path.dirname(out_key), exist_ok=True)
    pdf = os.path.join(out_user, "sand3d_blind_check_parts.pdf")
    pages[0].save(pdf, save_all=True, append_images=pages[1:], resolution=110)
    json.dump(key, open(out_key, "w"), indent=1)

    from openpyxl import Workbook
    from openpyxl.styles import Alignment, Font, PatternFill
    from openpyxl.worksheet.datavalidation import DataValidation
    wb = Workbook()
    ws = wb.active
    ws.title = "Blind check"
    procs = [LABEL[p] for p in LABEL]
    ws.append(["#", "Part id", "Size (mm)", "Your first-choice process", "Other acceptable processes (comma list)",
               "Makeable as drawn?", "Confidence (1 low – 3 high)", "Notes"])
    for row in rows:
        ws.append(row + ["", "", "", "", ""])
    for c in ws[1]:
        c.font = Font(bold=True)
        c.fill = PatternFill("solid", fgColor="E7F1FB")
        c.alignment = Alignment(wrap_text=True, vertical="top")
    for col, w in zip("ABCDEFGH", [5, 46, 18, 24, 36, 20, 16, 36]):
        ws.column_dimensions[col].width = w
    n = len(rows) + 1
    dv = DataValidation(type="list", formula1='"' + ",".join(procs + ["Other"]) + '"', allow_blank=True)
    ws.add_data_validation(dv)
    dv.add(f"D2:D{n}")
    dv2 = DataValidation(type="list", formula1='"Yes,Needs changes,No"', allow_blank=True)
    ws.add_data_validation(dv2)
    dv2.add(f"F2:F{n}")
    dv3 = DataValidation(type="list", formula1='"1,2,3"', allow_blank=True)
    ws.add_data_validation(dv3)
    dv3.add(f"G2:G{n}")
    ws.freeze_panes = "A2"
    g = wb.create_sheet("Guide")
    for line in [
        "Judge each part as a manufacturing engineer would, for a small batch (about 100 parts).",
        "Assume a sensible material for the part (e.g. aluminium or steel for machined parts, plastic for thin housings).",
        "First-choice process: the one a shop would most likely use. Other acceptable: any others that would also work.",
        "Makeable as drawn: Yes / Needs changes (small design edits) / No.",
        "Process names: " + ", ".join(procs) + ". Use Other plus a note for anything else.",
        "Do not look at the tool's earlier sheet while filling this one.",
    ]:
        g.append([line])
    g.column_dimensions["A"].width = 120
    xlsx = os.path.join(out_user, "sand3d_blind_check_sheet.xlsx")
    wb.save(xlsx)
    print(pdf, xlsx, len(rows))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
