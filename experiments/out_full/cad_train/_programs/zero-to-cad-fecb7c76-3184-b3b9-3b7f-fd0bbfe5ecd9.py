import sand3d as s3d

BLOCK_WIDTH = 80.0
BLOCK_DEPTH = 50.0
BASE_HEIGHT = 20.0
STEP_WIDTH = 50.0
STEP_DEPTH = 35.0
STEP_HEIGHT = 15.0
HOLE_DIAMETER = 6.0
HOLE_SPACING = 30.0
HOLE_OFFSET_Y = 0.0
CHAMFER_DIST = 2.0
RIB_WIDTH = 5.0
RIB_HEIGHT = 8.0
RIB_SPACING = 12.0

base = s3d.extrude("Base", s3d.rect(BLOCK_WIDTH, BLOCK_DEPTH), BASE_HEIGHT)
step = s3d.at(s3d.extrude("Step", s3d.rect(STEP_WIDTH, STEP_DEPTH), STEP_HEIGHT), z=BASE_HEIGHT)
s3d.join(base, step)
s3d.hole(base, HOLE_DIAMETER, depth=BASE_HEIGHT + STEP_HEIGHT, on=s3d.grid(2, 1, HOLE_SPACING).move(y=HOLE_OFFSET_Y))
rib_count = int(STEP_WIDTH // RIB_SPACING) + 1
ribs = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_WIDTH, RIB_HEIGHT), on=s3d.grid(rib_count, 1, RIB_SPACING), z=BASE_HEIGHT + STEP_HEIGHT)
s3d.join(base, ribs)