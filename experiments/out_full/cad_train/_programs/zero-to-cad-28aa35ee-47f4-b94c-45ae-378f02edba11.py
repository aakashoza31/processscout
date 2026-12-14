import sand3d as s3d

ARM_THICKNESS = 20
ARM_LENGTH = 30
THICKNESS = 12
POCKET_WIDTH = 30
POCKET_HEIGHT = 30
POCKET_DEPTH = 10
STUB_DIAMETER = 12
STUB_LENGTH = 30
CHAMFER_SIZE = 0.5
SLOT_WIDTH = 6
SLOT_LENGTH = ARM_LENGTH
BAR_LENGTH = 2 * ARM_LENGTH + ARM_THICKNESS

base = s3d.extrude("Part", s3d.rect(ARM_THICKNESS, BAR_LENGTH), THICKNESS)
horizontal = s3d.at(s3d.extrude("horizontal", s3d.rect(BAR_LENGTH, ARM_THICKNESS), THICKNESS), z=0)
s3d.join(base, horizontal)
stubs = s3d.at(s3d.cylinder("stub", STUB_DIAMETER, STUB_LENGTH), on=s3d.ring(4, ARM_LENGTH + ARM_THICKNESS / 2))
s3d.join(base, stubs)
s3d.chamfer(base, CHAMFER_SIZE, edges="top")