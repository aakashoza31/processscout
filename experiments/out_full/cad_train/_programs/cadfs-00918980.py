import sand3d as s3d

WIDTH = 35.0
HEIGHT = 22.0
CORNER_RADIUS = 6.0
HOLE_DIAMETER = 7.0
THICKNESS = 1.3
OFFSET = 25.0
TOP_EDGE_RADIUS = 0.5

plate = s3d.extrude("Plate", s3d.rect(WIDTH, HEIGHT, r=CORNER_RADIUS), THICKNESS)
s3d.hole(plate, HOLE_DIAMETER)
s3d.fillet(plate, TOP_EDGE_RADIUS, edges="top")
s3d.at(plate, z=OFFSET)