import sand3d as s3d

PLATE_WIDTH = 88.9
PLATE_HEIGHT = 38.1
PLATE_THICKNESS = 6.35
EDGE_CHAMFER = 5.08

chamfer_start = PLATE_THICKNESS - EDGE_CHAMFER
plate = s3d.extrude("Plate", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT), chamfer_start)
cap = s3d.extrude("Cap", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT), EDGE_CHAMFER, taper=45)
s3d.at(cap, z=chamfer_start)
s3d.join(plate, cap)
