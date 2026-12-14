import sand3d as s3d

LENGTH = 90.0
WIDTH = 30.0
THICKNESS = 3.0
CORNER_RADIUS = 5.0
EDGE_FILLET = 1.0
HOLE_RADIUS = 5.0
HOLE_X = -36.0
HOLE_Y = 6.0

plate = s3d.extrude("RoundedPlate", s3d.rect(LENGTH, WIDTH, r=CORNER_RADIUS), THICKNESS)
s3d.fillet(plate, EDGE_FILLET, edges="top bottom")
s3d.hole(plate, 2 * HOLE_RADIUS, on=(HOLE_X, HOLE_Y))