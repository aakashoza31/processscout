import sand3d as s3d

HUB_DIAMETER = 20
ARM_LENGTH = 40
ARM_WIDTH = 15
ARM_THICKNESS = 10
SHELL_THICKNESS = 1
MOUNT_HOLE_DIAMETER = 4
MOUNT_HOLE_OFFSET = 5

INNER_ARM_LENGTH = ARM_LENGTH - 2 * SHELL_THICKNESS
INNER_ARM_WIDTH = ARM_WIDTH - 2 * SHELL_THICKNESS
INNER_ARM_THICKNESS = ARM_THICKNESS - 2 * SHELL_THICKNESS
INNER_HUB_DIAMETER = HUB_DIAMETER - 2 * SHELL_THICKNESS
INNER_HUB_DEPTH = ARM_THICKNESS - SHELL_THICKNESS
HALF_SPAN = ARM_LENGTH / 2 - MOUNT_HOLE_OFFSET

horizontal = s3d.extrude("horizontal", s3d.rect(ARM_LENGTH, ARM_WIDTH), ARM_THICKNESS, both=True)
vertical = s3d.extrude("vertical", s3d.rect(ARM_WIDTH, ARM_LENGTH), ARM_THICKNESS, both=True)
hub = s3d.cylinder("hub", HUB_DIAMETER, ARM_THICKNESS)
solid = s3d.join(horizontal, vertical, hub)
s3d.transform(solid, z=ARM_THICKNESS / 2)

inner_horizontal = s3d.extrude("inner horizontal", s3d.rect(INNER_ARM_LENGTH, INNER_ARM_WIDTH), INNER_ARM_THICKNESS, both=True)
inner_vertical = s3d.extrude("inner vertical", s3d.rect(INNER_ARM_WIDTH, INNER_ARM_LENGTH), INNER_ARM_THICKNESS, both=True)
inner_hub = s3d.cylinder("inner hub", INNER_HUB_DIAMETER, INNER_HUB_DEPTH)
inner = s3d.join(inner_horizontal, inner_vertical, inner_hub)
s3d.transform(inner, z=ARM_THICKNESS - INNER_HUB_DEPTH / 2)
s3d.cut(solid, inner)

s3d.hole(solid, MOUNT_HOLE_DIAMETER, depth=ARM_THICKNESS, on=s3d.ring(4, HALF_SPAN).move(z=ARM_THICKNESS))