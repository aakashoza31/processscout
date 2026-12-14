import sand3d as s3d

HALF_WIDTH = 38.94
HALF_LENGTH = 95
THICKNESS = 6.95
CORNER_RADIUS = 5
EDGE_RADIUS = 3

plate = s3d.extrude("Rounded rectangular plate", s3d.rect(2 * HALF_WIDTH, 2 * HALF_LENGTH, r=CORNER_RADIUS), THICKNESS)
s3d.fillet(plate, EDGE_RADIUS, edges="top bottom")
s3d.transform(plate, z=0)