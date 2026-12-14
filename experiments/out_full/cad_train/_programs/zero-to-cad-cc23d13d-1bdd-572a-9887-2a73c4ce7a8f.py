import sand3d as s3d

SHAFT_RADIUS = 8.0
THICKNESS = 15.0
ARM_LENGTH = 35.0
ARM_WIDTH = 12.0
OVERLAP = 1.0

shaft = s3d.cylinder("shaft", SHAFT_RADIUS * 2, THICKNESS)
arm_length = ARM_LENGTH + OVERLAP
arm_offset = SHAFT_RADIUS - OVERLAP / 2 + ARM_LENGTH / 2

def arm(x, y, vertical=False):
    piece = s3d.box("arm", ARM_WIDTH if vertical else arm_length, arm_length if vertical else ARM_WIDTH, THICKNESS)
    return s3d.at(piece, x=x, y=y)

arms = [arm(arm_offset, 0), arm(-arm_offset, 0), arm(0, arm_offset, True), arm(0, -arm_offset, True)]
s3d.join(shaft, arms)