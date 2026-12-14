import sand3d as s3d

OUTER_DIAMETER = 80.0
WALL_THICKNESS = 5.0
LENGTH = 60.0
KEY_SLOT_WIDTH = 10.0
KEY_SLOT_DEPTH = WALL_THICKNESS + 2.0
KEY_SLOT_OFFSET = 15.0
TOP_CHAMFER = 1.0
MOUNT_HOLE_DIAMETER = 8.0
MOUNT_HOLE_SPACING = 30.0
MOUNT_HOLE_COUNT = 2
MOUNT_HOLE_OFFSET = 20.0
BOSS_DIAMETER = 30.0
BOSS_HEIGHT = 15.0
BOSS_OFFSET = (LENGTH - BOSS_HEIGHT) / 2

body = s3d.cylinder("body", OUTER_DIAMETER, LENGTH)
s3d.cut(body, s3d.at(s3d.cylinder("cavity", OUTER_DIAMETER - 2 * WALL_THICKNESS, LENGTH - WALL_THICKNESS), z=WALL_THICKNESS))
slot_height = LENGTH - 2 * KEY_SLOT_OFFSET
slot = s3d.at(s3d.box("key slot", KEY_SLOT_DEPTH, KEY_SLOT_WIDTH, slot_height), x=OUTER_DIAMETER / 2 - KEY_SLOT_DEPTH / 2, z=KEY_SLOT_OFFSET)
s3d.cut(body, slot)
support = s3d.at(s3d.cylinder("boss support", BOSS_DIAMETER, (LENGTH - BOSS_HEIGHT) / 2 - WALL_THICKNESS), z=WALL_THICKNESS)
s3d.join(body, support)
boss = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), z=BOSS_OFFSET)
s3d.join(body, boss)
s3d.chamfer(body, TOP_CHAMFER, angle=30.0)