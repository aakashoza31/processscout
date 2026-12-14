import sand3d as s3d

HALF_LENGTH = 29.21
HALF_HEIGHT = 9.906
THICKNESS = 12.7
OUTER_RADIUS = 2.54
SLOT_CENTER = 7.112
SLOT_WIDTH = 1.016
SLOT_DEPTH = 1.016

body = s3d.extrude("body", s3d.rect(2 * HALF_LENGTH, 2 * HALF_HEIGHT), THICKNESS)
s3d.fillet(body, OUTER_RADIUS)
relief = s3d.extrude("relief", s3d.rect(SLOT_WIDTH, 2 * SLOT_DEPTH), THICKNESS + OUTER_RADIUS)
s3d.fillet(relief, SLOT_WIDTH / 2)
reliefs = s3d.at(relief, on=s3d.grid(2, 2, 2 * SLOT_CENTER, 2 * (HALF_HEIGHT - SLOT_DEPTH / 2)))
s3d.cut(body, reliefs)