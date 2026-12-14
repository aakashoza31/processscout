import sand3d as s3d

R_BODY = 30.0
R_INNER = 10.0
T_BODY = 12.0
H_RIB = 6.0
R_RIB_OUTER = 35.0
CHAMFER_DIST = 0.8
SLOT_LENGTH = 14.0
SLOT_WIDTH = 3.0
POCKET_DEPTH = 4.0
POCKET_RADIUS = 6.0
RIB2_HEIGHT = 3.0
RIB2_OFFSET = 8.0

base = s3d.cylinder("Body", R_BODY * 2, T_BODY)
s3d.hole(base, R_INNER * 2)
rib = s3d.tube("Outer rib", R_RIB_OUTER * 2, R_BODY * 2, H_RIB)
s3d.join(base, rib)
slot = s3d.box("Radial slot cutter", SLOT_WIDTH, T_BODY + H_RIB, SLOT_LENGTH)
slot = s3d.at(slot, x=-(R_BODY - SLOT_WIDTH / 2), y=(T_BODY + H_RIB) / 2, z=-SLOT_LENGTH / 2 + T_BODY / 2)
s3d.cut(base, slot)