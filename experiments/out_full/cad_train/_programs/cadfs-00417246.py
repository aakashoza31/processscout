import sand3d as s3d

WIDTH = 40.0
HEIGHT = 15.0
THICKNESS = 3.0
CORNER_RADIUS = 3.0
EDGE_FILLET_RADIUS = 1.0

plate = s3d.extrude("Rounded plate", s3d.rect(WIDTH, HEIGHT, r=CORNER_RADIUS), THICKNESS)
s3d.transform(plate, z=-THICKNESS)
s3d.fillet(plate, EDGE_FILLET_RADIUS, edges="top bottom")