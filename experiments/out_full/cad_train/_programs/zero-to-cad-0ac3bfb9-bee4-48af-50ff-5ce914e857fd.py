import sand3d as s3d

ARM_LENGTH = 45.0
ARM_WIDTH = 15.0
ARM_THICKNESS = 8.0
CENTRAL_WIDTH = 20.0
BOSS_DIAMETER = 30.0
BOSS_HEIGHT = 12.0
KEYWAY_WIDTH = 5.0
KEYWAY_DEPTH = 4.0
KEYWAY_MARGIN = 4.0
CHAMFER_SIZE = 1.0

cross = s3d.poly([(-ARM_WIDTH / 2, CENTRAL_WIDTH / 2 + ARM_LENGTH), (ARM_WIDTH / 2, CENTRAL_WIDTH / 2 + ARM_LENGTH), (ARM_WIDTH / 2, CENTRAL_WIDTH / 2), (CENTRAL_WIDTH / 2, CENTRAL_WIDTH / 2), (CENTRAL_WIDTH / 2 + ARM_LENGTH, ARM_WIDTH / 2), (CENTRAL_WIDTH / 2 + ARM_LENGTH, -ARM_WIDTH / 2), (CENTRAL_WIDTH / 2, -ARM_WIDTH / 2), (CENTRAL_WIDTH / 2, -CENTRAL_WIDTH / 2), (ARM_WIDTH / 2, -CENTRAL_WIDTH / 2 - ARM_LENGTH), (-ARM_WIDTH / 2, -CENTRAL_WIDTH / 2 - ARM_LENGTH), (-ARM_WIDTH / 2, -CENTRAL_WIDTH / 2), (-CENTRAL_WIDTH / 2, -CENTRAL_WIDTH / 2), (-CENTRAL_WIDTH / 2 - ARM_LENGTH, -ARM_WIDTH / 2), (-CENTRAL_WIDTH / 2 - ARM_LENGTH, ARM_WIDTH / 2), (-CENTRAL_WIDTH / 2, ARM_WIDTH / 2)], chamfer=CHAMFER_SIZE)
base = s3d.extrude("CrossBase", cross, ARM_THICKNESS)
boss = s3d.at(s3d.cylinder("CentralBoss", BOSS_DIAMETER, BOSS_HEIGHT), z=ARM_THICKNESS)
s3d.join(base, boss)
clearance = BOSS_DIAMETER / 2 + KEYWAY_MARGIN
key_length = ARM_LENGTH - clearance
key_offset = clearance + key_length / 2
key_profile = s3d.poly([(-KEYWAY_WIDTH / 2, -key_length / 2 + key_offset), (KEYWAY_WIDTH / 2, -key_length / 2 + key_offset), (KEYWAY_WIDTH / 2, key_length / 2 + key_offset), (-KEYWAY_WIDTH / 2, key_length / 2 + key_offset)], chamfer=CHAMFER_SIZE)
cutter = s3d.extrude("KeywayCutter", key_profile, KEYWAY_DEPTH)
cutter = s3d.at(cutter, z=ARM_THICKNESS - KEYWAY_DEPTH)
s3d.cut(base, s3d.at(cutter, on=s3d.ring(4, 0, angle=360)))