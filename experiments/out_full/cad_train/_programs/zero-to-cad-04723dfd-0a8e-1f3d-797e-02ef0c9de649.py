import sand3d as s3d

SOCKET_WIDTH = 70.0
SOCKET_DEPTH = 50.0
SOCKET_HEIGHT = 20.0
BOSS_DIAMETER = 20.0
BOSS_HEIGHT = 12.0
SLOT_WIDTH = 8.0
SLOT_HEIGHT = 30.0
SLOT_OFFSET_Y = 10.0
POCKET_WIDTH = 30.0
POCKET_DEPTH = 20.0
POCKET_HEIGHT = 8.0
CHAMFER_SIZE = 1.0

base = s3d.at(s3d.box("Socket", SOCKET_WIDTH, SOCKET_DEPTH, SOCKET_HEIGHT), x=-5, y=-5)
s3d.chamfer(base, CHAMFER_SIZE, edges="all", angle=30)
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT), x=30, y=20)
s3d.join(base, boss)
slot_tool = s3d.extrude("Slot cutter", s3d.rect(SLOT_WIDTH, SLOT_HEIGHT), SOCKET_HEIGHT + CHAMFER_SIZE)
slot_tool = s3d.at(slot_tool, z=-CHAMFER_SIZE)
s3d.cut(base, s3d.at(s3d.copy(slot_tool), x=-1, y=30), s3d.at(slot_tool, x=57, y=10))
pocket = s3d.extrude("Pocket cutter", s3d.rect(POCKET_WIDTH, POCKET_DEPTH), POCKET_HEIGHT + CHAMFER_SIZE)
pocket = s3d.at(pocket, x=30, y=20, z=-CHAMFER_SIZE)
s3d.cut(base, pocket)