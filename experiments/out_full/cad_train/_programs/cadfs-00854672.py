import sand3d as s3d

HALF_WIDTH = 25.0
HALF_HEIGHT = 9.0
THICKNESS = 2.0
Z_CENTER = 26.0
HOLE_CENTER_X = 20.5
HOLE_HALF_WIDTH = 2.0
HOLE_HALF_HEIGHT = 6.5
OUTER_CORNER_RADIUS = 3.5
HOLE_CORNER_RADIUS = 1.0
EDGE_RADIUS = 1.0

plate = s3d.extrude("Plate", s3d.rect(2 * HALF_WIDTH, 2 * HALF_HEIGHT, r=OUTER_CORNER_RADIUS), THICKNESS)
s3d.pocket(plate, s3d.rect(2 * HOLE_HALF_WIDTH, 2 * HOLE_HALF_HEIGHT, r=HOLE_CORNER_RADIUS), depth=THICKNESS, on=[plate.face("top").move(x=-HOLE_CENTER_X), plate.face("top").move(x=HOLE_CENTER_X)])
s3d.fillet(plate, EDGE_RADIUS, edges="top bottom")