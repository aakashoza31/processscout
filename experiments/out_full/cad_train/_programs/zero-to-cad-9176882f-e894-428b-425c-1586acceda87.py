import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 40.0
BASE_THICKNESS = 8.0
SLOT_TOP_WIDTH = 30.0
SLOT_TOP_HEIGHT = 4.0
SLOT_STEM_WIDTH = 12.0
SLOT_STEM_HEIGHT = 12.0
SLOT_DEPTH = 6.0
RIB_LENGTH = 30.0
RIB_WIDTH = 12.0
RIB_THICKNESS = 4.0
RIB_MARGIN = 5.0
CHAMFER_SIZE = 1.0
HOLE_DIA = 4.0
HOLE_MARGIN = 8.0

base = s3d.box("Base", BASE_LENGTH, BASE_WIDTH, BASE_THICKNESS)
s3d.pocket(base, s3d.rect(SLOT_TOP_WIDTH, SLOT_TOP_HEIGHT), depth=SLOT_DEPTH, on=base.face("top"))
stem_y = -(SLOT_TOP_HEIGHT / 2 + SLOT_STEM_HEIGHT / 2)
s3d.pocket(base, s3d.rect(SLOT_STEM_WIDTH, SLOT_STEM_HEIGHT), depth=SLOT_DEPTH, on=base.face("top").move(y=stem_y))
rib_offset = BASE_LENGTH / 2 - RIB_MARGIN - RIB_LENGTH / 2
ribs = s3d.at(s3d.box("Rib", RIB_LENGTH, RIB_WIDTH, RIB_THICKNESS), on=base.face("bottom"))
ribs = s3d.at(ribs, x=rib_offset)
rib_other = s3d.transform(s3d.copy(ribs), mirror="x")
s3d.join(base, ribs, rib_other)
s3d.hole(base, HOLE_DIA, on=s3d.grid(2, 1, BASE_LENGTH - 2 * HOLE_MARGIN))
s3d.chamfer(base, CHAMFER_SIZE, edges="side")