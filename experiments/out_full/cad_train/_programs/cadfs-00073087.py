import sand3d as s3d

OUTER_HALF_WIDTH = 102.15
OUTER_HALF_DEPTH = 42.15
INSET = 2.0
BASE_DEPTH = 2.0
OVERALL_DEPTH = 4.0

plate = s3d.extrude("SteppedPlate", s3d.rect(2 * OUTER_HALF_WIDTH, 2 * OUTER_HALF_DEPTH), OVERALL_DEPTH)
s3d.pocket(plate, s3d.rect(2 * (OUTER_HALF_WIDTH - INSET), 2 * (OUTER_HALF_DEPTH - INSET)), depth=OVERALL_DEPTH - BASE_DEPTH, on=plate.face("top"))