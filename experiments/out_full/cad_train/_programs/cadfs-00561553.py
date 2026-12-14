import sand3d as s3d

LENGTH = 1200.0
WIDTH = 620.0
THICKNESS = 40.0
EDGE_RADIUS = 5.0
BASE_Z = 25.0

plate = s3d.extrude("Plate", s3d.rect(LENGTH, WIDTH, r=EDGE_RADIUS), THICKNESS)
s3d.fillet(plate, EDGE_RADIUS, edges="all")
