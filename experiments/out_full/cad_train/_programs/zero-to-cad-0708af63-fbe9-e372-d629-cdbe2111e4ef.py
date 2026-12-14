import sand3d as s3d

SOCKET_OUTER_DIAMETER = 80.0
SOCKET_DEPTH = 40.0
WALL_THICKNESS = 6.0
BOSS_DIAMETER = 30.0
BOSS_HEIGHT = 15.0
CLEARANCE_HOLE_DIAMETER = 20.0
FILLET_RADIUS = 0.5

socket = s3d.transform(s3d.cylinder("Socket", SOCKET_OUTER_DIAMETER, SOCKET_DEPTH), y=-SOCKET_DEPTH / 2, z=SOCKET_OUTER_DIAMETER / 2, rx=-90)
cavity_depth = SOCKET_DEPTH - BOSS_HEIGHT / 2
cavity = s3d.transform(s3d.cylinder("Cavity tool", SOCKET_OUTER_DIAMETER - WALL_THICKNESS * 2, cavity_depth), y=-SOCKET_DEPTH / 2 + BOSS_HEIGHT / 2, z=SOCKET_OUTER_DIAMETER / 2, rx=-90)
s3d.cut(socket, cavity)
hole_tool = s3d.transform(s3d.cylinder("Hole tool", CLEARANCE_HOLE_DIAMETER, BOSS_HEIGHT + WALL_THICKNESS), y=-SOCKET_DEPTH / 2, z=SOCKET_OUTER_DIAMETER / 2, rx=-90)
s3d.cut(socket, hole_tool)
s3d.soften(socket, FILLET_RADIUS, angle=30)