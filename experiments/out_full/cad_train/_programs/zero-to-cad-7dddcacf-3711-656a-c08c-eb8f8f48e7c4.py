import sand3d as s3d

CORE_DIAMETER = 20.0
CORE_LENGTH = 15.0
ARM_LENGTH = 30.0
ARM_WIDTH = 12.0
ARM_THICKNESS = CORE_LENGTH
FLANGE_LENGTH = 20.0
FLANGE_WIDTH = 24.0
FLANGE_THICKNESS = CORE_LENGTH
GROOVE_WIDTH = 8.0
GROOVE_MARGIN = 3.0
GROOVE_DEPTH = 3.0
CHAMFER_SIZE = 1.0

OFFSET = CORE_DIAMETER / 2 + ARM_LENGTH + FLANGE_LENGTH / 2
GROOVE_LENGTH = FLANGE_LENGTH - 2 * GROOVE_MARGIN
CROSS_LENGTH = ARM_LENGTH * 2 + CORE_DIAMETER
frames = [s3d.Frame((OFFSET, 0, 0)), s3d.Frame((-OFFSET, 0, 0)), s3d.Frame((0, OFFSET, 0)), s3d.Frame((0, -OFFSET, 0))]
body = s3d.cylinder("central body", CORE_DIAMETER, CORE_LENGTH)
vertical = s3d.box("vertical arm", ARM_WIDTH, CROSS_LENGTH, ARM_THICKNESS)
horizontal = s3d.box("horizontal arm", CROSS_LENGTH, ARM_WIDTH, ARM_THICKNESS)
s3d.join(body, vertical, horizontal)
flanges = s3d.at(s3d.box("flange", FLANGE_WIDTH, FLANGE_LENGTH, FLANGE_THICKNESS), on=frames)
s3d.join(body, flanges)
grooves = s3d.at(s3d.box("groove cutter", GROOVE_WIDTH, GROOVE_LENGTH, CORE_LENGTH), on=frames, z=GROOVE_DEPTH-CORE_LENGTH)
s3d.cut(body, grooves)
s3d.chamfer(body, CHAMFER_SIZE)