import sand3d as s3d

ARM_LENGTH = 40
ARM_WIDTH = 20
CENTRAL_REGION = 25
THICKNESS = 10
WALL_THICKNESS = 2
FILLET_RADIUS = 0.5
HOLE_DIAMETER = 8
CAVITY_RADIUS = 6
HOLE_SPACING = 12
HOLE_PITCH = 15
HOLES_PER_ARM = 2
NOTCH_WIDTH = ARM_WIDTH * 0.6
NOTCH_DEPTH = 5

outer_length = CENTRAL_REGION + 2 * ARM_LENGTH
inner_length = CENTRAL_REGION - 2 * WALL_THICKNESS + 2 * (ARM_LENGTH - WALL_THICKNESS)
outer = s3d.extrude("cross", s3d.rect(ARM_WIDTH, outer_length, r=FILLET_RADIUS), THICKNESS)
outer_arm = s3d.extrude("horizontal", s3d.rect(outer_length, ARM_WIDTH, r=FILLET_RADIUS), THICKNESS)
s3d.join(outer, outer_arm)
inner = s3d.extrude("inner", s3d.rect(ARM_WIDTH - 2 * WALL_THICKNESS, inner_length), THICKNESS + 2)
inner_arm = s3d.extrude("inner horizontal", s3d.rect(inner_length, ARM_WIDTH - 2 * WALL_THICKNESS), THICKNESS + 2)
s3d.join(inner, inner_arm)
inner = s3d.at(inner, z=-1)
s3d.cut(outer, inner)
