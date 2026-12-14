import sand3d as s3d

ARM_LENGTH = 70.0
ARM_WIDTH = 20.0
THICKNESS = 12.0
SHELL_THICKNESS = 2.0
NOTCH_WIDTH = 6.0
NOTCH_DEPTH = 2.0
POCKET_RADIUS = 10.0
HOLE_DIAMETER = 6.0
CHAMFER_DISTANCE = 0.5

base = s3d.box("horizontal", ARM_LENGTH, ARM_WIDTH, THICKNESS)
vertical = s3d.box("vertical", ARM_WIDTH, ARM_LENGTH, THICKNESS)
s3d.join(base, vertical)
inner_length = ARM_LENGTH - 2 * SHELL_THICKNESS
inner_width = ARM_WIDTH - 2 * SHELL_THICKNESS
inner_height = THICKNESS - 2 * SHELL_THICKNESS
cavity = s3d.box("inner_horizontal", inner_length, inner_width, inner_height)
inner_vertical = s3d.box("inner_vertical", inner_width, inner_length, inner_height)
s3d.join(cavity, inner_vertical)
s3d.at(cavity, z=SHELL_THICKNESS)
s3d.cut(base, cavity)
s3d.hole(base, 2 * POCKET_RADIUS)
s3d.chamfer(base, CHAMFER_DISTANCE, angle=30.0)
