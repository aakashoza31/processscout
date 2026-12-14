import sand3d as s3d

BASE_WIDTH = 80.0
BASE_DEPTH = 60.0
BASE_HEIGHT = 30.0
STEP_WIDTH = 50.0
STEP_DEPTH = 40.0
STEP_HEIGHT = 10.0
HOLE_DIAMETER = 6.0
HOLE_SPACING_X = 20.0
HOLE_SPACING_Y = 20.0
HOLE_ROWS = 2
HOLE_COLS = 3
FILLET_RADIUS = 2.0
CHAMFER_DISTANCE = 0.5
RIB_HEIGHT = 8.0
RIB_THICKNESS = 4.0
SLOT_WIDTH = 8.0
SLOT_LENGTH = 30.0

base = s3d.box("Housing", BASE_WIDTH, BASE_DEPTH, BASE_HEIGHT)
shoulder = s3d.extrude("Shoulder", s3d.rect(STEP_WIDTH, STEP_DEPTH), STEP_HEIGHT)
s3d.fillet(shoulder, FILLET_RADIUS, edges="top")
shoulder = s3d.at(shoulder, z=BASE_HEIGHT)
s3d.join(base, shoulder)
slot = s3d.extrude("Side slot", s3d.rect(BASE_WIDTH + 2 * CHAMFER_DISTANCE, SLOT_LENGTH), SLOT_WIDTH)
slot = s3d.at(slot, z=(BASE_HEIGHT - SLOT_WIDTH) / 2)
s3d.cut(base, slot)
s3d.chamfer(base, CHAMFER_DISTANCE, edges="side")
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(HOLE_COLS, HOLE_ROWS, HOLE_SPACING_X, HOLE_SPACING_Y).move(z=BASE_HEIGHT + STEP_HEIGHT))