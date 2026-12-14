import sand3d as s3d

PLATE_WIDTH = 609.6
PLATE_HEIGHT = 609.6
PLATE_THICKNESS = 25.4
CORNER_RADIUS = 50.8
EDGE_RADIUS = 5.08

plate = s3d.extrude("rounded_plate", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT, r=CORNER_RADIUS), PLATE_THICKNESS)
s3d.fillet(plate, EDGE_RADIUS, edges="top bottom")