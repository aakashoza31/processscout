import sand3d as s3d
import math

PANEL_WIDTH = 80
PANEL_HEIGHT = 60
PANEL_THICKNESS = 3
RIM_WIDTH = 2
RIM_HEIGHT = 2
CHAMFER_DISTANCE = 0.5
COUNTERSINK_DIAMETER = 8
COUNTERSINK_ANGLE = 82
HOLE_DIAMETER = 5
HOLE_SPACING = 12
NUM_HOLES = 5

base = s3d.box("panel", PANEL_WIDTH, PANEL_HEIGHT, PANEL_THICKNESS)
rim = s3d.extrude("rim", s3d.rect(PANEL_WIDTH, PANEL_HEIGHT), RIM_HEIGHT, on=base.face("top"))
inner = s3d.extrude("rim opening", s3d.rect(PANEL_WIDTH - 2 * RIM_WIDTH, PANEL_HEIGHT - 2 * RIM_WIDTH), RIM_HEIGHT, on=base.face("top"))
s3d.cut(rim, inner)
s3d.join(base, rim)
hole_y = -PANEL_HEIGHT / 2 + 15
holes = s3d.grid(NUM_HOLES, 1, HOLE_SPACING).move(y=hole_y)
s3d.hole(base, HOLE_DIAMETER, on=holes, depth=PANEL_THICKNESS + RIM_HEIGHT, csk=(COUNTERSINK_DIAMETER, COUNTERSINK_ANGLE))
s3d.chamfer(base, CHAMFER_DISTANCE, angle=45)