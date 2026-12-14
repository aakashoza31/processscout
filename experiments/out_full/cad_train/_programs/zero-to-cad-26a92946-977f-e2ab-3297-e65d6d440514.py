import sand3d as s3d

ARM_LENGTH = 90
ARM_WIDTH = 30
ARM_THICKNESS = 6
TIP_LENGTH = 10
RIB_HEIGHT = 1.5
RIB_WIDTH = 4
RIB_SPACING = 6
HOLE_DIAMETER = 8
HOLE_OFFSET = 20
CHAMFER_DIST = 0.5

RIB_X_COUNT = 1
RIB_Y_COUNT = 6
RIB_PITCH = RIB_SPACING + RIB_WIDTH

base = s3d.extrude("Arm", s3d.poly([(-ARM_WIDTH / 2, -ARM_LENGTH / 2), (ARM_WIDTH / 2, -ARM_LENGTH / 2), (ARM_WIDTH / 2, ARM_LENGTH / 2 - TIP_LENGTH), (0, ARM_LENGTH / 2), (-ARM_WIDTH / 2, ARM_LENGTH / 2 - TIP_LENGTH)]), ARM_THICKNESS)
s3d.chamfer(base, CHAMFER_DIST, angle=45)
s3d.hole(base, HOLE_DIAMETER, on=(0, HOLE_OFFSET - ARM_LENGTH / 2))

pocket_width = ARM_WIDTH * 0.6
pocket_length = TIP_LENGTH * 0.8
pocket_depth = ARM_THICKNESS / 2 - 0.2
pocket_y = ARM_LENGTH / 2 - TIP_LENGTH / 2
s3d.pocket(base, s3d.rect(pocket_width, pocket_length), depth=pocket_depth, on=s3d.Frame((0, pocket_y, ARM_THICKNESS)))

ribs = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_WIDTH, RIB_HEIGHT), on=s3d.grid(RIB_X_COUNT, RIB_Y_COUNT, 0, RIB_PITCH), z=ARM_THICKNESS)
s3d.join(base, ribs)