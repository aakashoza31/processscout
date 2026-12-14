import sand3d as s3d
import math

OUTER_FLAT = 60.0
THICKNESS = 8.0
POCKET_WIDTH = 30.0
POCKET_HEIGHT = 20.0
POCKET_DEPTH = 4.0
CHAMFER = 0.8
MOUNTING_HOLE_DIA = 4.0
MOUNTING_HOLE_SPACING = 40.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = 4.0
RIB_COUNT = 3

HEX_DIAMETER = OUTER_FLAT / math.cos(math.pi / 6)
NOTCH_WIDTH = OUTER_FLAT * 0.2
NOTCH_DEPTH = THICKNESS * 0.5

base = s3d.extrude("HexZSpacer", s3d.polygon(6, HEX_DIAMETER), THICKNESS)
notch = s3d.at(s3d.box("NotchExtension", NOTCH_WIDTH, NOTCH_DEPTH, THICKNESS), x=HEX_DIAMETER / 2)
s3d.join(base, notch)
s3d.hole(base, MOUNTING_HOLE_DIA, on=s3d.grid(2, 1, MOUNTING_HOLE_SPACING))
s3d.pocket(base, s3d.rect(POCKET_WIDTH, POCKET_HEIGHT), depth=POCKET_DEPTH, on=base.face("top"))
s3d.chamfer(base, CHAMFER, edges="top")