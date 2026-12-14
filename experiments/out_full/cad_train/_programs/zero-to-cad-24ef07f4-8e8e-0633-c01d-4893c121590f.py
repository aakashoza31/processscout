import sand3d as s3d

BLOCK_LENGTH = 70.0
BLOCK_WIDTH = 70.0
BLOCK_THICKNESS = 15.0
BEARING_DIAMETER = 22.0
BEARING_DEPTH = 8.0
HOLE_DIAMETER = 5.0
HOLE_CLEARANCE = 5.0
CHAMFER_SIZE = 1.0
FILLET_RADIUS = 2.0
RIB_WIDTH = 5.0
RIB_HEIGHT = 3.0
RIB_OFFSET = 20.0

base = s3d.extrude("Base", s3d.rect(BLOCK_LENGTH, BLOCK_WIDTH, r=FILLET_RADIUS), BLOCK_THICKNESS)
s3d.chamfer(base, CHAMFER_SIZE, edges="top")
s3d.hole(base, BEARING_DIAMETER, depth=BEARING_DEPTH, on=base.face("bottom"))
relief_profile = s3d.rect(RIB_WIDTH, BLOCK_LENGTH - 2 * RIB_OFFSET)
relief = s3d.extrude("rib relief", relief_profile, RIB_HEIGHT)
relief_a = s3d.at(s3d.copy(relief), x=RIB_OFFSET)
relief_b = s3d.at(s3d.copy(relief), x=-RIB_OFFSET)
relief_c = s3d.at(s3d.copy(relief), x=0, y=RIB_OFFSET, rz=90)
relief_d = s3d.at(relief, x=0, y=-RIB_OFFSET, rz=90)
s3d.cut(base, relief_a, relief_b, relief_c, relief_d)
s3d.hole(base, HOLE_DIAMETER, on=s3d.ring(6, BLOCK_LENGTH / 2 - HOLE_CLEARANCE))