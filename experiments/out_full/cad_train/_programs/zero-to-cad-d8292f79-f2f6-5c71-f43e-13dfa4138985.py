import sand3d as s3d

ARM_LENGTH = 80.0
ARM_WIDTH = 20.0
ARM_THICKNESS = 8.0
RIB_HEIGHT = 12.0
RIB_THICKNESS = 4.0
HOLE_DIAMETER = 6.0
HOLE_OFFSET = 30.0
RIB_OFFSET_STEP = 12.0
RIB_COUNT = 3
HOLE_CUTTER_EXTRA_DEPTH = 2.0
HOLE_CUTTER_DEPTH = ARM_THICKNESS + HOLE_CUTTER_EXTRA_DEPTH

def add_rib(base, x, y):
    rib = s3d.at(s3d.box("rib", RIB_THICKNESS, RIB_HEIGHT, ARM_THICKNESS), x=x, y=y)
    return s3d.join(base, rib)

base = s3d.box("base", ARM_WIDTH, ARM_LENGTH, ARM_THICKNESS)
horizontal = s3d.at(s3d.box("horizontal arm", ARM_LENGTH, ARM_WIDTH, ARM_THICKNESS), y=ARM_WIDTH)
s3d.join(base, horizontal)
base = add_rib(base, RIB_OFFSET_STEP, RIB_OFFSET_STEP)
base = add_rib(base, 2 * RIB_OFFSET_STEP, 2 * RIB_OFFSET_STEP)
base = add_rib(base, 3 * RIB_OFFSET_STEP, 3 * RIB_OFFSET_STEP)
s3d.hole(base, 2 * HOLE_DIAMETER, on=(HOLE_OFFSET, HOLE_OFFSET))