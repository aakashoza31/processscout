import sand3d as s3d
OUTER_DIAMETER = 60
LENGTH = 40
WALL_THICKNESS = 3
HUB_DIAMETER = 20
HUB_LENGTH = 20
KEY_SLOT_WIDTH = 6
KEY_SLOT_HEIGHT = 12
KEY_SLOT_DEPTH = 5
REAR_CHAMFER = 2
MOUNT_HOLE_DIAMETER = 4
MOUNT_HOLE_SPACING = 30
BOSS_HEIGHT = 5
BOSS_DIAMETER = HUB_DIAMETER / 2
CLEARANCE = WALL_THICKNESS
CUTTER_DEPTH = KEY_SLOT_DEPTH + CLEARANCE
HOLE_LENGTH = OUTER_DIAMETER + 2 * CLEARANCE
OUTER_RADIUS = OUTER_DIAMETER / 2
INNER_RADIUS = OUTER_RADIUS - WALL_THICKNESS

housing = s3d.cylinder("housing", OUTER_DIAMETER, LENGTH)
cavity = s3d.at(s3d.cylinder("cavity", INNER_RADIUS * 2, LENGTH - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(housing, cavity)
hub = s3d.at(s3d.cylinder("hub", HUB_DIAMETER, HUB_LENGTH), y=LENGTH / 2 - HUB_LENGTH / 2, z=LENGTH / 2 - HUB_LENGTH / 2)
s3d.join(housing, hub)
slot = s3d.at(s3d.box("key_slot", CUTTER_DEPTH, KEY_SLOT_WIDTH, KEY_SLOT_HEIGHT), x=OUTER_RADIUS - KEY_SLOT_DEPTH / 2, y=-KEY_SLOT_WIDTH / 2, z=LENGTH / 2 - KEY_SLOT_HEIGHT / 2)
s3d.cut(housing, slot)
hole_tools = [s3d.at(s3d.cylinder("mount_hole", MOUNT_HOLE_DIAMETER, HOLE_LENGTH), x=OUTER_RADIUS - HOLE_LENGTH / 2, y=MOUNT_HOLE_SPACING / 2, z=LENGTH / 2, ry=90), s3d.at(s3d.cylinder("mount_hole", MOUNT_HOLE_DIAMETER, HOLE_LENGTH), x=OUTER_RADIUS - HOLE_LENGTH / 2, y=-MOUNT_HOLE_SPACING / 2, z=LENGTH / 2, ry=90)]
s3d.cut(housing, hole_tools)
boss = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), y=LENGTH - HUB_LENGTH / 2, z=0)
s3d.join(housing, boss)
s3d.chamfer(housing, REAR_CHAMFER, edges="top bottom", angle=45)