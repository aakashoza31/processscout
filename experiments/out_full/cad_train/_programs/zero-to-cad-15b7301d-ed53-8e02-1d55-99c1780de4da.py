import sand3d as s3d

BASE_WIDTH = 80
BASE_DEPTH = 60
BLOCK_HEIGHT = 30
CUTOUT_WIDTH = 40
CUTOUT_DEPTH = 20
SLOT_WIDTH = 20
SLOT_LENGTH = 50
SLOT_DEPTH = 10
HOLE_DIAMETER = 6
HOLE_PITCH_X = 30
HOLE_PITCH_Y = 30
HOLE_ROWS = 2
HOLE_COLS = 2
FILLET_RADIUS = 1.5
RIB_WIDTH = 6
RIB_HEIGHT = 10
RIB_SPACING = 12

base = s3d.box("base", BASE_WIDTH, BASE_DEPTH, BLOCK_HEIGHT)
s3d.fillet(base, FILLET_RADIUS, edges="top")
s3d.pocket(base, s3d.rect(CUTOUT_WIDTH, CUTOUT_DEPTH), depth=BLOCK_HEIGHT, on=base.face("top"))
slot_frame = base.face("top").move(y=-(BASE_DEPTH / 2 - SLOT_DEPTH / 2))
s3d.pocket(base, s3d.rect(SLOT_WIDTH, SLOT_LENGTH), depth=BLOCK_HEIGHT, on=slot_frame)
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(HOLE_COLS, HOLE_ROWS, HOLE_PITCH_X, HOLE_PITCH_Y))
rib = s3d.box("rib", BASE_WIDTH - 2 * RIB_SPACING, BASE_DEPTH - 2 * RIB_SPACING, RIB_HEIGHT)
s3d.join(base, rib)