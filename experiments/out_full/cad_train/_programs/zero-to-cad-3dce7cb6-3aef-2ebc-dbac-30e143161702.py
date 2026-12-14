import sand3d as s3d

SOCKET_WIDTH = 80.0
SOCKET_DEPTH = 60.0
SOCKET_HEIGHT = 30.0
WALL_THICKNESS = 5.0
BOSS_DIAMETER = 30.0
BOSS_HEIGHT = 10.0
VENT_SLOT_WIDTH = 4.0
VENT_SLOT_LENGTH = 20.0
VENT_SLOT_DEPTH = 5.0
CHAMFER_SIZE = 2.0
MOUNT_HOLE_DIA = 5.0
MOUNT_HOLE_OFFSET = 10.0

socket = s3d.at(s3d.box("Socket", SOCKET_WIDTH, SOCKET_DEPTH, SOCKET_HEIGHT), x=-7.5, y=-7.5)
cavity = s3d.at(s3d.box("Cavity", SOCKET_WIDTH - 2 * WALL_THICKNESS, SOCKET_DEPTH - 2 * WALL_THICKNESS, SOCKET_HEIGHT - WALL_THICKNESS), x=-2.5, y=-2.5)
s3d.cut(socket, cavity)
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT), x=32.5, y=22.5, z=SOCKET_HEIGHT - WALL_THICKNESS)
s3d.chamfer(boss, CHAMFER_SIZE, edges="top", angle=30)
s3d.join(socket, boss)
vent = s3d.at(s3d.box("Vent cutter", VENT_SLOT_WIDTH, VENT_SLOT_LENGTH, VENT_SLOT_DEPTH + WALL_THICKNESS + 2 * CHAMFER_SIZE), x=32.5, y=-10, z=SOCKET_HEIGHT / 2 + VENT_SLOT_DEPTH / 2)
s3d.cut(socket, vent)
s3d.hole(socket, MOUNT_HOLE_DIA, on=[(-17.5, -27.5), (47.5, -27.5), (-17.5, 27.5), (47.5, 27.5)], depth=WALL_THICKNESS)