import sand3d as s3d

OUTER_WIDTH = 76.2
OUTER_HEIGHT = 63.5
CORNER_RADIUS = 12.7
THICKNESS = 12.7
HOLE_RADIUS = 2.15
HOLE_X = 25.4
HOLE_Y = 19.05

plate = s3d.extrude("RoundedPlate", s3d.rect(OUTER_WIDTH, OUTER_HEIGHT, r=CORNER_RADIUS), THICKNESS)
s3d.hole(plate, 2 * HOLE_RADIUS, on=s3d.grid(2, 2, 2 * HOLE_X, 2 * HOLE_Y))