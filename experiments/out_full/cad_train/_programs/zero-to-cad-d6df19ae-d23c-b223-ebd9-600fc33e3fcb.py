import sand3d as s3d

BASE_WIDTH = 100
BASE_LENGTH = 100
BASE_THICKNESS = 5
HOLE_DIAMETER = 5
FILLET_RADIUS = 0.2

plate = s3d.box("Plate", BASE_WIDTH, BASE_LENGTH, BASE_THICKNESS)
s3d.hole(plate, HOLE_DIAMETER)
s3d.fillet(plate, FILLET_RADIUS, edges="top")