import sand3d as s3d

CLAMP_LENGTH = 80.0
CLAMP_WIDTH = 40.0
CLAMP_HEIGHT = 20.0
MIN_WIDTH = 28.0
WALL_THICKNESS = 4.0
SLOT_WIDTH = 12.0
SLOT_DEPTH = 6.0
FILLET_RADIUS = 2.0
HOLE_DIA = 5.0
HOLE_SPACING = 30.0
RIB_WIDTH = 20.0
RIB_HEIGHT = 6.0
RIB_THICKNESS = 3.0

body = s3d.loft("ClampBody", s3d.at(s3d.rect(CLAMP_WIDTH, CLAMP_HEIGHT), z=0), s3d.at(s3d.rect(MIN_WIDTH, CLAMP_HEIGHT), z=CLAMP_LENGTH / 2))
slot = s3d.at(s3d.extrude("SlotCutter", s3d.rect(SLOT_WIDTH, SLOT_DEPTH + WALL_THICKNESS), SLOT_DEPTH), y=CLAMP_HEIGHT / 2 - (SLOT_DEPTH + WALL_THICKNESS) / 2, z=CLAMP_LENGTH / 4 - SLOT_DEPTH / 2)
s3d.cut(body, slot)
s3d.hole(body, HOLE_DIA, on=s3d.grid(2, 1, HOLE_SPACING))
rib = s3d.at(s3d.extrude("TopRib", s3d.rect(RIB_WIDTH, RIB_HEIGHT), RIB_THICKNESS), z=CLAMP_LENGTH / 2)
s3d.join(body, rib)