import sand3d as s3d
PLATE_LENGTH = 130.0
PLATE_WIDTH = 16.0
PLATE_THICKNESS = 3.0
HOLE_RADIUS = 2.575
CHAMFER_WIDTH = 0.2
plate = s3d.box("Plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
s3d.hole(plate, 2 * HOLE_RADIUS)
s3d.chamfer(plate, CHAMFER_WIDTH, edges="hole")