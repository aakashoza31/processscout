import sand3d as s3d

BASE_WIDTH = 70.0
BASE_DEPTH = 30.0
BASE_HEIGHT = 8.0
SHANK_HEIGHT = 25.0
SHANK_BOTTOM_DIA = 20.0
SHANK_TOP_DIA = 10.0
SLOT_WIDTH = 5.0
SLOT_HEIGHT = 6.0
SLOT_OFFSET = 12.0
CHAMFER = 1.0
COUNTERBORE_DIA = 4.0
COUNTERBORE_CBORE_DIA = 7.0
COUNTERBORE_DEPTH = 5.0

base = s3d.box("Part", BASE_WIDTH, BASE_DEPTH, BASE_HEIGHT)
shank = s3d.at(s3d.cone("shank", SHANK_BOTTOM_DIA, SHANK_HEIGHT, d2=SHANK_TOP_DIA), z=BASE_HEIGHT)
s3d.join(base, shank)
slot = s3d.extrude("slot tool", s3d.rect(SLOT_WIDTH, BASE_DEPTH / 2), SLOT_HEIGHT)
slot = s3d.at(slot, y=BASE_DEPTH / 4, z=BASE_HEIGHT / 2 + SLOT_OFFSET - SLOT_HEIGHT / 2)
slot_other = s3d.transform(s3d.copy(slot), mirror="y")
s3d.cut(base, slot, slot_other)
s3d.hole(base, COUNTERBORE_DIA, cbore=(COUNTERBORE_CBORE_DIA, COUNTERBORE_DEPTH), on=(0, 0))