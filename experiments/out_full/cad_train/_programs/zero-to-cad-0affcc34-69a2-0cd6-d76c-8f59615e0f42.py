import sand3d as s3d

PLATE_WIDTH = 100.0
PLATE_DEPTH = 80.0
PLATE_THICKNESS = 6.0
CHAMFER_SIZE = 1.0
CUT_DIAMETER = 40.0

plate = s3d.extrude("plate", s3d.rect(PLATE_WIDTH, PLATE_DEPTH, chamfer=CHAMFER_SIZE), PLATE_THICKNESS, both=True)
s3d.hole(plate, CUT_DIAMETER, depth=None)
s3d.at(plate, z=PLATE_THICKNESS / 2)