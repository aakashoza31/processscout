import sand3d as s3d

PLATE_DIAMETER = 80.0
PLATE_THICKNESS = 8.0
BOSS_DIAMETER = 30.0
BOSS_HEIGHT = 12.0
ARM_WIDTH = 20.0
ARM_LENGTH = 35.0
ARM_THICKNESS = PLATE_THICKNESS
SLOT_WIDTH = 6.0
SLOT_LENGTH = 18.0
HOLE_DIAMETER = 8.0
HOLE_PITCH_RADIUS = 40.0
NUM_HOLES = 3
RIB_HEIGHT = 3.0
RIB_WIDTH = 10.0
RIB_DEPTH = 6.0
CHAMFER_SIZE = 1.0

arm_center_x = BOSS_DIAMETER / 2 + ARM_WIDTH / 2
x_centering = 0.0745
base = s3d.at(s3d.cylinder("plate", PLATE_DIAMETER, PLATE_THICKNESS), x=x_centering, z=RIB_HEIGHT)
boss = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), x=x_centering, z=PLATE_THICKNESS + RIB_HEIGHT)
s3d.join(base, boss)
arm = s3d.at(s3d.box("arm", ARM_WIDTH, ARM_LENGTH, ARM_THICKNESS), x=arm_center_x + x_centering, z=RIB_HEIGHT)
s3d.join(base, arm)
rib = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_DEPTH, RIB_HEIGHT), x=x_centering, y=-PLATE_DIAMETER / 4, z=0)
s3d.join(base, rib)
slot_tool = s3d.at(s3d.box("slot", SLOT_WIDTH, SLOT_LENGTH, ARM_THICKNESS + 2.0), x=arm_center_x + x_centering, z=RIB_HEIGHT - 1.0)
s3d.cut(base, slot_tool)
s3d.hole(base, HOLE_DIAMETER, on=s3d.ring(NUM_HOLES, HOLE_PITCH_RADIUS).move(x=x_centering))
s3d.chamfer(base, CHAMFER_SIZE, angle=30)