import sand3d as s3d

ARM_LENGTH = 60.0
ARM_WIDTH = 15.0
THICKNESS = 10.0
BOSS_DIAMETER = 25.0
BOSS_HEIGHT = 12.0
HOLE_DIAMETER = 5.0
HOLE_OFFSET_RADIUS = (ARM_LENGTH / 2) - 8.0
CHAMFER_DISTANCE = 1.2

body = s3d.extrude("CrossBody", s3d.poly([
    (-ARM_WIDTH / 2, ARM_LENGTH / 2),
    (ARM_WIDTH / 2, ARM_LENGTH / 2),
    (ARM_WIDTH / 2, ARM_WIDTH / 2),
    (ARM_LENGTH / 2, ARM_WIDTH / 2),
    (ARM_LENGTH / 2, -ARM_WIDTH / 2),
    (ARM_WIDTH / 2, -ARM_WIDTH / 2),
    (ARM_WIDTH / 2, -ARM_LENGTH / 2),
    (-ARM_WIDTH / 2, -ARM_LENGTH / 2),
    (-ARM_WIDTH / 2, -ARM_WIDTH / 2),
    (-ARM_LENGTH / 2, -ARM_WIDTH / 2),
    (-ARM_LENGTH / 2, ARM_WIDTH / 2),
    (-ARM_WIDTH / 2, ARM_WIDTH / 2),
], chamfer=CHAMFER_DISTANCE), THICKNESS)
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT), z=THICKNESS)
s3d.join(body, boss)
s3d.hole(body, HOLE_DIAMETER, depth=THICKNESS, on=s3d.ring(8, HOLE_OFFSET_RADIUS))