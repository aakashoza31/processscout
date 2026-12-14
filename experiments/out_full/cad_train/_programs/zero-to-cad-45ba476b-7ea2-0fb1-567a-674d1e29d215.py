import sand3d as s3d
LENGTH_TOTAL = 80.0
WIDTH = 30.0
THICKNESS = 5.0
POCKET_LEN = 30.0
POCKET_WIDTH = 15.0
POCKET_DEPTH = 2.0
NOTCH_LEN = 20.0
NOTCH_WIDTH = 6.0
NOTCH_DEPTH = 4.0
FILLET_RADIUS = 2.0
RIB_WIDTH = 8.0
RIB_HEIGHT = 6.0
RIB_THICK = 2.0
RIB_SPACING = 20.0
HOLE_DIA = 4.0
HOLE_SPACING = 40.0
SLOT_WIDTH = 4.0

plate = s3d.box("BasePlate", LENGTH_TOTAL, WIDTH, THICKNESS)
s3d.pocket(plate, s3d.rect(POCKET_LEN, POCKET_WIDTH), depth=POCKET_DEPTH, on=plate.face("top"))
notch = s3d.box("SideNotchCutter", NOTCH_DEPTH, NOTCH_LEN, NOTCH_WIDTH)
s3d.cut(plate,
    s3d.at(s3d.copy(notch), x=-LENGTH_TOTAL / 2 + NOTCH_DEPTH / 2, z=THICKNESS / 2),
    s3d.at(notch, x=LENGTH_TOTAL / 2 - NOTCH_DEPTH / 2, z=THICKNESS / 2))
s3d.hole(plate, HOLE_DIA, on=s3d.grid(2, 1, HOLE_SPACING))
s3d.pocket(plate, s3d.rect(POCKET_LEN, SLOT_WIDTH), depth=THICKNESS / 2, on=plate.face("top"))