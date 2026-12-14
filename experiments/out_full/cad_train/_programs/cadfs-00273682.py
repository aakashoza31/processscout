import sand3d as s3d

OUTER_SIDE = 20
FRAME_WIDTH = 2.5
OPENING_SIDE = OUTER_SIDE - 2 * FRAME_WIDTH
CUT_EXTENSION = FRAME_WIDTH

solid = s3d.box("CubeFrame", OUTER_SIDE, OUTER_SIDE, OUTER_SIDE)
x_tunnel = s3d.at(s3d.box("XOpening", OUTER_SIDE + 2 * CUT_EXTENSION, OPENING_SIDE, OPENING_SIDE), z=OUTER_SIDE / 2 - OPENING_SIDE / 2)
y_tunnel = s3d.at(s3d.box("YOpening", OPENING_SIDE, OUTER_SIDE + 2 * CUT_EXTENSION, OPENING_SIDE), z=OUTER_SIDE / 2 - OPENING_SIDE / 2)
z_tunnel = s3d.at(s3d.box("ZOpening", OPENING_SIDE, OPENING_SIDE, OUTER_SIDE + 2 * CUT_EXTENSION), z=OUTER_SIDE / 2 - (OUTER_SIDE + 2 * CUT_EXTENSION) / 2)
s3d.cut(solid, x_tunnel, y_tunnel, z_tunnel)