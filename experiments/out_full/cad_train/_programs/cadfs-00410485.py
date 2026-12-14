import sand3d as s3d

BODY_RADIUS = 5.15
BODY_LENGTH = 42.0
OUTER_EDGE_RADIUS = 1.5
HOLE_RADIUS = 0.856
CUT_DEPTH = 25.0
SLOT_X0 = 2.12
SLOT_X1 = 5.91
SLOT_Y0 = -1.51
SLOT_Y1 = 1.42
SLOT_WIDTH = SLOT_Y1 - SLOT_Y0
SLOT_CENTER_Y = (SLOT_Y0 + SLOT_Y1) / 2
SLOT_CENTER_X = (SLOT_X0 + SLOT_X1) / 2
SLOT_LENGTH = SLOT_X1 - SLOT_X0
CUT_BOTTOM_Z = BODY_LENGTH - CUT_DEPTH

body = s3d.cylinder("Body", BODY_RADIUS * 2, BODY_LENGTH)
s3d.fillet(body, OUTER_EDGE_RADIUS, edges="top bottom")
s3d.hole(body, HOLE_RADIUS * 2, depth=CUT_DEPTH, on=(0, 0, BODY_LENGTH))
slot = s3d.box("Side opening cutter", SLOT_LENGTH, SLOT_WIDTH, CUT_DEPTH)
slot = s3d.at(slot, x=SLOT_CENTER_X, y=SLOT_CENTER_Y, z=CUT_BOTTOM_Z)
s3d.cut(body, slot)
s3d.fillet(body, 0.35, edges="all")