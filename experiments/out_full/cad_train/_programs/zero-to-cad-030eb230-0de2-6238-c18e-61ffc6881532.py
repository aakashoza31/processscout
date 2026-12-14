import sand3d as s3d
import math

WIDTH = 80.0
HEIGHT = 50.0
BACK_THICKNESS = 5.0
STEP_HEIGHT = 8.0
CHAMFER_SIZE = 1.0
HEX_RADIUS = 3.0
HEX_PITCH = 10.0
MARGIN = 5.0

TOTAL_THICKNESS = BACK_THICKNESS + STEP_HEIGHT
HEX_DIAMETER = 2 * HEX_RADIUS
ROW_SPACING = HEX_PITCH * math.sqrt(3) / 2.0

plate = s3d.box("Perforated plate", WIDTH, HEIGHT, TOTAL_THICKNESS)
s3d.chamfer(plate, CHAMFER_SIZE, edges="top")
cols = int((WIDTH - 2 * MARGIN) // HEX_PITCH) + 1
rows = int((HEIGHT - 2 * MARGIN) // ROW_SPACING) + 1
xs = [-WIDTH / 2 + MARGIN + i * HEX_PITCH for i in range(cols)]
ys = [-HEIGHT / 2 + MARGIN + j * ROW_SPACING for j in range(rows)]
frames = []
for row, y in enumerate(ys):
    offset = 0 if row % 2 == 0 else HEX_PITCH / 2
    for x in xs:
        px = x + offset
        if abs(px) <= WIDTH / 2 - MARGIN and abs(y) <= HEIGHT / 2 - MARGIN:
            frames.append(s3d.Frame((px, y, 0)))
cutter = s3d.extrude("hex cutter", s3d.polygon(6, HEX_DIAMETER), TOTAL_THICKNESS + 2 * CHAMFER_SIZE, on=s3d.Frame((0, 0, -CHAMFER_SIZE)))
s3d.cut(plate, s3d.at(cutter, on=frames))