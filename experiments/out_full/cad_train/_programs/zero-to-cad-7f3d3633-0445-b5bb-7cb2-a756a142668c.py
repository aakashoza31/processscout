import sand3d as s3d
import math

INSERT_LENGTH = 80.0
INSERT_WIDTH = 40.0
INSERT_HEIGHT = 30.0
CAV_WIDTH = 30.0
CAV_DEPTH = 20.0
DRAFT_ANGLE = 5.0
SLOT_WIDTH = 10.0
SLOT_DEPTH = 5.0
HOLE_DIA = 5.0
EDGE_MARGIN = 5.0
CHAMFER_DIST = 1.0

CAVITY_BOTTOM_WIDTH = CAV_WIDTH - 2.0 * CAV_DEPTH * math.tan(math.radians(DRAFT_ANGLE))
PX = INSERT_LENGTH / 2.0 - EDGE_MARGIN - HOLE_DIA / 2.0
PY = INSERT_WIDTH / 2.0 - EDGE_MARGIN - HOLE_DIA / 2.0

base = s3d.extrude("Base", s3d.rect(INSERT_LENGTH, INSERT_WIDTH, chamfer=CHAMFER_DIST), INSERT_HEIGHT)
cavity = s3d.extrude("Cavity", s3d.rect(CAVITY_BOTTOM_WIDTH, CAVITY_BOTTOM_WIDTH), CAV_DEPTH, taper=-DRAFT_ANGLE)
cavity = s3d.at(cavity, z=INSERT_HEIGHT-CAV_DEPTH)
s3d.cut(base, cavity)
slot_length = CAV_DEPTH - 2.0
slot = s3d.box("Slot", slot_length, SLOT_WIDTH, SLOT_DEPTH)
slot = s3d.at(slot, x=-slot_length/2.0, y=INSERT_WIDTH/2.0, z=INSERT_HEIGHT-CAV_DEPTH/2.0-SLOT_DEPTH/2.0)
s3d.cut(base, slot)
s3d.hole(base, HOLE_DIA, on=s3d.grid(2, 2, 2*PX, 2*PY))