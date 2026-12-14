import sand3d as s3d

OUTER_DIAMETER = 100.0
INNER_DIAMETER = 30.0
THICKNESS = 8.0
SLOT_WIDTH = 12.0
SLOT_LENGTH = OUTER_DIAMETER * 0.9
CHAMFER_SIZE = 1.0
MOUNT_HOLE_DIAMETER = 6.0
MOUNT_HOLE_RADIUS = 35.0
BOSS_DIAMETER = 16.0
BOSS_HEIGHT = 4.0

plate = s3d.cylinder("plate", OUTER_DIAMETER, THICKNESS)
boss = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), z=-BOSS_HEIGHT)
s3d.join(plate, boss)
s3d.hole(plate, INNER_DIAMETER, depth=THICKNESS + BOSS_HEIGHT)
s3d.hole(plate, MOUNT_HOLE_DIAMETER, on=s3d.ring(4, MOUNT_HOLE_RADIUS))
slot = s3d.at(s3d.extrude("slot cutter", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), THICKNESS + CHAMFER_SIZE), z=THICKNESS - (THICKNESS + CHAMFER_SIZE) / 2)
s3d.cut(plate, slot)
s3d.chamfer(plate, CHAMFER_SIZE, edges="cut", angle=30)