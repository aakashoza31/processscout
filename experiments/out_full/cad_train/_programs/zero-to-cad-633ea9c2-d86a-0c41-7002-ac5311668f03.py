import sand3d as s3d
import math
OUTER_DIA = 60.0
CAP_THICKNESS = 12.0
PIN_RAD = 4.0
PIN_H = 6.0
HOLE_DIA = 6.0
CSK_DIA = 10.0
CSK_ANGLE = 82.0
HOLE_OFFSET = 20.0
CHAMFER = 0.3
RIB_WIDTH = 30.0
RIB_HEIGHT = 3.0
RIB_THICK = 2.0
POCKET_WIDTH = 20.0
POCKET_DEPTH = 4.0
POCKET_OFFSET = 10.0
CLEARANCE = 1.0
CSK_DEPTH = (CSK_DIA / 2 - HOLE_DIA / 2) / math.tan(math.radians(CSK_ANGLE / 2))
base = s3d.cylinder("cap", OUTER_DIA, CAP_THICKNESS)
rib = s3d.at(s3d.box("underside rib", RIB_WIDTH, RIB_THICK, RIB_HEIGHT), z=-RIB_HEIGHT)
s3d.join(base, rib)
pin = s3d.at(s3d.cylinder("pin", PIN_RAD * 2, PIN_H), z=CAP_THICKNESS)
s3d.join(base, pin)
s3d.hole(base, HOLE_DIA, depth=CAP_THICKNESS, on=s3d.grid(2, 1, HOLE_OFFSET * 2))
s3d.hole(base, HOLE_DIA, csk=(CSK_DIA, CSK_ANGLE), on=s3d.grid(2, 1, HOLE_OFFSET * 2).move(z=CAP_THICKNESS))
pocket_profile = s3d.rect(POCKET_WIDTH, POCKET_WIDTH, chamfer=CHAMFER)
pocket_tool = s3d.extrude("pocket cutter", pocket_profile, POCKET_DEPTH + CLEARANCE)
pocket_tool = s3d.at(pocket_tool, x=POCKET_OFFSET, y=0, z=-RIB_HEIGHT-CLEARANCE)
s3d.cut(base, pocket_tool)