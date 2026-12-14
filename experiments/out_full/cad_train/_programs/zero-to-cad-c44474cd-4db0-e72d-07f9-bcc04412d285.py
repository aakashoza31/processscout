import sand3d as s3d

HOUSING_WIDTH = 80.0
HOUSING_DEPTH = 60.0
HOUSING_HEIGHT = 40.0
WALL_THICKNESS = 4.0
SOCKET_WIDTH = 30.0
SOCKET_HEIGHT = 20.0
SOCKET_CENTER_Z = 10.0
SOCKET_FILLET = 0.8
RECESS_WIDTH = 40.0
RECESS_DEPTH = 8.0
RECESS_CENTER_Z = 30.0
RECESS_FILLET = 1.0
MOUNT_HOLE_DIA = 5.0
MOUNT_HOLE_SPACING = 30.0
MOUNT_HOLE_START_Z = 5.0

housing = s3d.box("Housing", HOUSING_WIDTH, HOUSING_DEPTH, HOUSING_HEIGHT)
cavity = s3d.box("Cavity tool", HOUSING_WIDTH - 2 * WALL_THICKNESS, HOUSING_DEPTH - 2 * WALL_THICKNESS, HOUSING_HEIGHT - 2 * WALL_THICKNESS)
cavity = s3d.at(cavity, z=WALL_THICKNESS)
s3d.cut(housing, cavity)
socket = s3d.box("Socket tool", SOCKET_WIDTH, WALL_THICKNESS * 2, SOCKET_HEIGHT)
socket = s3d.at(socket, y=HOUSING_DEPTH / 2 - WALL_THICKNESS, z=SOCKET_CENTER_Z)
s3d.cut(housing, socket)
recess = s3d.box("Recess tool", RECESS_WIDTH, WALL_THICKNESS * 2, RECESS_DEPTH)
recess = s3d.at(recess, y=-HOUSING_DEPTH / 2 + WALL_THICKNESS, z=RECESS_CENTER_Z)
s3d.cut(housing, recess)
hole_tool = s3d.cylinder("Mount hole tool", MOUNT_HOLE_DIA, HOUSING_WIDTH + WALL_THICKNESS)
hole_tool = s3d.at(hole_tool, y=0, z=MOUNT_HOLE_START_Z, ry=90)
hole_tool = s3d.at(hole_tool, z=MOUNT_HOLE_START_Z + MOUNT_HOLE_SPACING)
s3d.cut(housing, hole_tool)