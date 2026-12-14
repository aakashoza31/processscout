import sand3d as s3d

MAX_DIM = 100
ARM_LENGTH = 30
ARM_WIDTH = 12
FLANGE_EXTENSION = 8
THICKNESS = 6
BOSS_RADIUS = 10
BOSS_HEIGHT = 4
CLEARANCE_HOLE_DIAMETER = 7
FILLET_RADIUS = 1.0
CHAMFER_DISTANCE = 0.8
RIB_THICKNESS = 2
RIB_WIDTH = 3
RIB_LENGTH = 20

HOLE_OFFSET = ARM_LENGTH + FLANGE_EXTENSION / 2
HORIZONTAL_LENGTH = 2 * (ARM_LENGTH + FLANGE_EXTENSION)
RIB_OFFSET = ARM_WIDTH / 2 + RIB_THICKNESS / 2

plate = s3d.extrude("Cross", s3d.rect(ARM_WIDTH, HORIZONTAL_LENGTH), THICKNESS)
other_arm = s3d.extrude("Cross arm", s3d.rect(HORIZONTAL_LENGTH, ARM_WIDTH), THICKNESS)
s3d.join(plate, other_arm)
rib_x = s3d.extrude("Vertical rib", s3d.rect(RIB_THICKNESS, RIB_LENGTH), THICKNESS)
rib_y = s3d.extrude("Horizontal rib", s3d.rect(RIB_LENGTH, RIB_THICKNESS), THICKNESS)
s3d.join(plate, s3d.at(rib_x, x=RIB_OFFSET), s3d.at(s3d.copy(rib_x), x=-RIB_OFFSET), s3d.at(rib_y, y=RIB_OFFSET), s3d.at(s3d.copy(rib_y), y=-RIB_OFFSET))
boss = s3d.at(s3d.cylinder("Boss", 2 * BOSS_RADIUS, BOSS_HEIGHT), z=THICKNESS)
s3d.join(plate, boss)
s3d.hole(plate, CLEARANCE_HOLE_DIAMETER, on=s3d.ring(4, HOLE_OFFSET))