import sand3d as s3d

ARM_LENGTH = 80.0
ARM_WIDTH = 20.0
THICKNESS = 10.0
HOLE_DIAMETER = 15.0
RIB_WIDTH = 5.0
RIB_HEIGHT = 3.0
RIB_SPACING = 12.0
CHAMFER_SIZE = 1.5

base = s3d.extrude("Cross", s3d.poly([(-ARM_WIDTH / 2, -ARM_LENGTH / 2), (ARM_WIDTH / 2, -ARM_LENGTH / 2), (ARM_WIDTH / 2, -ARM_WIDTH / 2), (ARM_LENGTH / 2, -ARM_WIDTH / 2), (ARM_LENGTH / 2, ARM_WIDTH / 2), (ARM_WIDTH / 2, ARM_WIDTH / 2), (ARM_WIDTH / 2, ARM_LENGTH / 2), (-ARM_WIDTH / 2, ARM_LENGTH / 2), (-ARM_WIDTH / 2, ARM_WIDTH / 2), (-ARM_LENGTH / 2, ARM_WIDTH / 2), (-ARM_LENGTH / 2, -ARM_WIDTH / 2), (-ARM_WIDTH / 2, -ARM_WIDTH / 2)]), THICKNESS)
s3d.hole(base, HOLE_DIAMETER)
s3d.chamfer(base, CHAMFER_SIZE, edges="top bottom")

rib_offset = ARM_WIDTH / 2 + RIB_SPACING / 2
rib_arms = s3d.extrude("Rib", s3d.rect(RIB_WIDTH, RIB_HEIGHT), RIB_HEIGHT)
ribs = s3d.at(rib_arms, on=[s3d.Frame((rib_offset, 0, THICKNESS)), s3d.Frame((-rib_offset, 0, THICKNESS)), s3d.Frame((0, rib_offset, THICKNESS)), s3d.Frame((0, -rib_offset, THICKNESS))])
s3d.join(base, ribs)