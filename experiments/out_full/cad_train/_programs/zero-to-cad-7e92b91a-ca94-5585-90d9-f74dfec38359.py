import sand3d as s3d

ARM_LENGTH = 80
ARM_WIDTH = 20
ARM_THICKNESS = 10
BOSS_DIAMETER = 30
BOSS_HEIGHT = 15
SENSOR_HOLE_DIA = 12
MOUNT_HOLE_DIA = 5
MOUNT_HOLE_OFFSET = 5
RELIEF_WIDTH = 12
RELIEF_DEPTH = 5
RELIEF_OFFSET = 3
RIB_WIDTH = 4
RIB_HEIGHT = 5
RIB_SPACING = 10
CHAMFER_DIST = 0.5

base = s3d.box("Base", ARM_LENGTH, ARM_WIDTH, ARM_THICKNESS)
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT), z=ARM_THICKNESS)
s3d.join(base, boss)
ribs = s3d.box("Rib", RIB_WIDTH, ARM_WIDTH, RIB_HEIGHT)
ribs = s3d.at(ribs, on=s3d.grid(6, 1, RIB_SPACING).move(x=-RIB_SPACING / 2), z=ARM_THICKNESS)
s3d.join(base, ribs)
s3d.hole(base, SENSOR_HOLE_DIA, on=(0, 0))
s3d.hole(base, MOUNT_HOLE_DIA, on=[(-ARM_LENGTH / 2 + MOUNT_HOLE_OFFSET, 0), (ARM_LENGTH / 2 - MOUNT_HOLE_OFFSET, 0)])
relief_y = ARM_WIDTH / 2 - RELIEF_OFFSET - RELIEF_DEPTH / 2
relief = s3d.box("Relief", RELIEF_WIDTH, RELIEF_DEPTH, RELIEF_DEPTH)
relief = s3d.at(relief, y=relief_y, z=ARM_THICKNESS - RELIEF_DEPTH)
s3d.cut(base, relief)
channel = s3d.box("Channel", ARM_LENGTH - 20, 6, ARM_THICKNESS / 2)
channel = s3d.at(channel, z=ARM_THICKNESS + BOSS_HEIGHT - ARM_THICKNESS / 4)
island = s3d.cylinder("Channel island", 6, ARM_THICKNESS / 2 + 2)
island = s3d.at(island, z=ARM_THICKNESS + BOSS_HEIGHT - ARM_THICKNESS / 4 - 1)
s3d.cut(channel, island)
s3d.cut(base, channel)
s3d.chamfer(base, CHAMFER_DIST, angle=30)