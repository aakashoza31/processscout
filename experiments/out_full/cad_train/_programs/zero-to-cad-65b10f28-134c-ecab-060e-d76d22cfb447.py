import sand3d as s3d

OUTER_WIDTH = 80.0
OUTER_LENGTH = 100.0
BASE_THICKNESS = 5.0
STEP_WIDTH = 60.0
STEP_LENGTH = 80.0
STEP_EXTRA_THICKNESS = 5.0

plate = s3d.extrude("base", s3d.rect(OUTER_WIDTH, OUTER_LENGTH), BASE_THICKNESS)
step = s3d.at(s3d.extrude("step", s3d.rect(STEP_WIDTH, STEP_LENGTH), STEP_EXTRA_THICKNESS), z=BASE_THICKNESS)
s3d.join(plate, step)