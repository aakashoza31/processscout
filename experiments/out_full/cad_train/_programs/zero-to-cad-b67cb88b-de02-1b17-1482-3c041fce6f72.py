import sand3d as s3d

CAP_DIAMETER = 80.0
CAP_HEIGHT = 12.0
HOLE_DIAMETER = 20.0
EDGE_CHAMFER = 1.0
LIP_EXTENSION = 2.0
LIP_HEIGHT = 0.8

PLATE_SIDE = CAP_DIAMETER + 2 * LIP_EXTENSION
plate = s3d.extrude("lip", s3d.rect(PLATE_SIDE, PLATE_SIDE, chamfer=EDGE_CHAMFER), LIP_HEIGHT)
cap = s3d.cylinder("cap", CAP_DIAMETER, CAP_HEIGHT)
s3d.hole(cap, HOLE_DIAMETER)
s3d.join(cap, plate)