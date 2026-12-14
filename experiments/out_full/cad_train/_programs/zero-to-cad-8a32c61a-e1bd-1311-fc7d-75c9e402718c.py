import sand3d as s3d
import math

OUTER_DIA = 60.0
PIN_HOLE_DIA = 10.0
BEARING_SLOT_WIDTH = 15.0
BEARING_SLOT_HEIGHT = 20.0
GUIDE_LENGTH = 80.0
DRAFT_ANGLE = 5.0
FILLET_RADIUS = 2.0
CHAMFER_DIST = 1.0
RIB_WIDTH = 5.0
RIB_HEIGHT = 8.0
RIB_SPACING = 20.0

part = s3d.extrude("Part", s3d.rect(OUTER_DIA, OUTER_DIA), GUIDE_LENGTH, taper=DRAFT_ANGLE)
s3d.hole(part, PIN_HOLE_DIA, on=(0, 0))
side = s3d.Frame((0, OUTER_DIA / 2, GUIDE_LENGTH / 2), normal=(0, -1, 0), up=(0, 0, 1))
slot_tool = s3d.at(s3d.box("slot tool", BEARING_SLOT_WIDTH, BEARING_SLOT_HEIGHT, GUIDE_LENGTH / 2 + 2.0), on=side, z=-(GUIDE_LENGTH / 4))
s3d.cut(part, slot_tool)
rib_frames = s3d.grid(3, 1, RIB_SPACING).move(y=OUTER_DIA / 2)
rib_tool = s3d.at(s3d.box("rib tool", RIB_WIDTH, RIB_HEIGHT, GUIDE_LENGTH / 4 + 2.0), on=side, z=-(GUIDE_LENGTH / 8))
s3d.cut(part, s3d.at(rib_tool, on=rib_frames))