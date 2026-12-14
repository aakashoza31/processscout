import sand3d as s3d

PIN_DIAMETER = 20.0
PLATE_WIDTH = 80.0
PLATE_LENGTH = 80.0
STEP_HEIGHT = 10.0
LOFT_STEPS = 5
CLEARANCE_DIAMETER = 12.0
CHAMFER_SIZE = 1.0

body = s3d.loft("LoftedPlate",
    s3d.at(s3d.circle(PIN_DIAMETER), z=0),
    s3d.at(s3d.rect(32.0, 32.0), z=STEP_HEIGHT),
    s3d.at(s3d.rect(44.0, 44.0), z=2 * STEP_HEIGHT),
    s3d.at(s3d.rect(56.0, 56.0), z=3 * STEP_HEIGHT),
    s3d.at(s3d.rect(68.0, 68.0), z=4 * STEP_HEIGHT),
    s3d.at(s3d.rect(PLATE_WIDTH - 2 * CHAMFER_SIZE, PLATE_LENGTH - 2 * CHAMFER_SIZE), z=LOFT_STEPS * STEP_HEIGHT))
s3d.hole(body, CLEARANCE_DIAMETER, csk=(CLEARANCE_DIAMETER + 2 * CHAMFER_SIZE, 90))
