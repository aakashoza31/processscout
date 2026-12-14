import sand3d as s3d

BASE_WIDTH = 40
HOLE_RADIUS = 15
THICKNESS = 10

plate = s3d.box("Plate", BASE_WIDTH, BASE_WIDTH, THICKNESS)
s3d.hole(plate, 2 * HOLE_RADIUS)
