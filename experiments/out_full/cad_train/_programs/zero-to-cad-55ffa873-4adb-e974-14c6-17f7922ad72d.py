import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 8.0
GROOVE_OFFSET = 4.0
GROOVE_DEPTH = 2.0
CHAMFER_DISTANCE = 1.0

plate = s3d.extrude("Plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, chamfer=CHAMFER_DISTANCE), PLATE_THICKNESS)
groove = s3d.extrude("Groove cutter", s3d.rect(PLATE_LENGTH - 2 * GROOVE_OFFSET, PLATE_WIDTH - 2 * GROOVE_OFFSET, chamfer=CHAMFER_DISTANCE), GROOVE_DEPTH * 2)
groove = s3d.at(groove, z=PLATE_THICKNESS - GROOVE_DEPTH)
s3d.cut(plate, groove)