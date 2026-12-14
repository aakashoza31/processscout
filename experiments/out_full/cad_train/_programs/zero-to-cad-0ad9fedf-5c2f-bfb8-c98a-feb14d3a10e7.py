import sand3d as s3d
ARM_LENGTH = 80.0
ARM_WIDTH = 20.0
ARM_THICKNESS = 12.0
BOSS_RADIUS = 6.0
BOSS_HEIGHT = ARM_THICKNESS
CHANNEL_WIDTH = 8.0
CHANNEL_HEIGHT = 6.0
CHANNEL_DEPTH = ARM_THICKNESS - 2.0
CHANNEL_LENGTH = 45.0
HOLE_DIAMETER = 5.0
HOLE_DEPTH = 15.0
HOLE_OFFSET_Y = ARM_WIDTH / 4.0
RIB_WIDTH = 4.0
RIB_HEIGHT = 3.0
RIB_SPACING = 10.0
CHAMFER_DIST = 0.2
CUTTER_EXTENSION = CHAMFER_DIST * 10.0
base = s3d.box("Arm", ARM_LENGTH, ARM_WIDTH, ARM_THICKNESS)
boss = s3d.cylinder("Boss", 2 * BOSS_RADIUS, BOSS_HEIGHT)
s3d.chamfer(boss, CHAMFER_DIST, edges="top")
left_boss = s3d.at(s3d.copy(boss), x=-ARM_LENGTH / 2 + BOSS_RADIUS, z=ARM_THICKNESS / 2)
right_boss = s3d.at(boss, x=ARM_LENGTH / 2 - BOSS_RADIUS, z=ARM_THICKNESS / 2)
s3d.join(base, left_boss, right_boss)
channel = s3d.at(s3d.box("Channel cutter", CHANNEL_LENGTH, CHANNEL_WIDTH, CHANNEL_DEPTH + CUTTER_EXTENSION), z=1 + CUTTER_EXTENSION / 2)
s3d.cut(base, channel)
s3d.hole(base, HOLE_DIAMETER, depth=HOLE_DEPTH, on=(0, HOLE_OFFSET_Y))
ribs = s3d.at(s3d.box("Ribs", RIB_WIDTH, ARM_WIDTH - 2 * RIB_WIDTH, RIB_HEIGHT), on=s3d.grid(7, 1, RIB_SPACING), z=ARM_THICKNESS / 2)
s3d.join(base, ribs)