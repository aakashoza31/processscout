import sand3d as s3d

HALF_WIDTH = 38.95
HALF_LENGTH = 79.1
CORNER_RADIUS = 10.0
THICKNESS = 7.3
BOTTOM_FILLET_RADIUS = 6.0
TOP_CHAMFER_WIDTH = 0.8

plate = s3d.extrude("Rounded plate", s3d.rect(2 * HALF_WIDTH, 2 * HALF_LENGTH, r=CORNER_RADIUS), THICKNESS)
s3d.fillet(plate, BOTTOM_FILLET_RADIUS, edges="bottom")
s3d.chamfer(plate, TOP_CHAMFER_WIDTH, edges="top")