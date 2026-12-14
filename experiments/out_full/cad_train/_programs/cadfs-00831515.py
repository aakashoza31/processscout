import sand3d as s3d

HALF_X = 22.86
HALF_Y = 17.78
CORNER_X = 19.05
CORNER_Y = 13.97
THICKNESS = 1.27
BEVEL_WIDTH = 0.25

plate = s3d.extrude("Rounded plate", s3d.rect(2 * HALF_X, 2 * HALF_Y, r=HALF_X - CORNER_X), THICKNESS)
s3d.fillet(plate, BEVEL_WIDTH, edges="all")