import sand3d as s3d
OUTER_WIDTH = 60.0
HEIGHT = 30.0
LENGTH = 80.0
WALL_THICKNESS = 6.0
SLOT_WIDTH = 12.0
SLOT_LENGTH = 40.0
SLOT_OFFSET_FROM_BOTTOM = 9.0
BOSS_DIAMETER = 12.0
BOSS_DEPTH = 8.0
BOSS_OFFSET_FROM_LEFT = 20.0
FILLET_RADIUS = 2.0
CHAMFER_DEPTH = 1.0
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_CBORE_DIAMETER = 6.0
MOUNT_HOLE_CBORE_DEPTH = 3.0
channel = s3d.extrude("C-profile", s3d.poly([(26, -15), (-34, -15), (-34, 15), (26, 15), (26, 9), (-28, 9), (-28, -9), (26, -9)], fillet=FILLET_RADIUS), LENGTH)
s3d.chamfer(channel, CHAMFER_DEPTH, edges="top")
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_DEPTH), x=28)
s3d.join(channel, boss)