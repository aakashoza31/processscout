import sand3d as s3d

THICKNESS = 12.7
OUTER_RADIUS = 12.7
HOLE_RADIUS = 9.525
LEFT_X = -51.67
LEFT_Y = 20.32
RIGHT_X = 44.14
RIGHT_Y = 54.13
BRIDGE_A_X = 31.61
BRIDGE_A_Y = 56.16
BRIDGE_B_X = -44.59
BRIDGE_B_Y = 30.87
BRIDGE_C_X = 33.17
BRIDGE_C_Y = 47.74
BRIDGE_D_X = -41.22
BRIDGE_D_Y = 13.09

bridge = s3d.extrude("ConnectingWeb", s3d.poly([(BRIDGE_A_X, BRIDGE_A_Y), (BRIDGE_B_X, BRIDGE_B_Y), (BRIDGE_D_X, BRIDGE_D_Y), (BRIDGE_C_X, BRIDGE_C_Y)]), THICKNESS)
left_boss = s3d.at(s3d.cylinder("LeftBoss", OUTER_RADIUS * 2, THICKNESS), x=LEFT_X, y=LEFT_Y)
right_boss = s3d.at(s3d.cylinder("RightBoss", OUTER_RADIUS * 2, THICKNESS), x=RIGHT_X, y=RIGHT_Y)
s3d.join(bridge, left_boss, right_boss)
s3d.hole(bridge, HOLE_RADIUS * 2, on=[s3d.Frame((LEFT_X, LEFT_Y, 0)), s3d.Frame((RIGHT_X, RIGHT_Y, 0))])