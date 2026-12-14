import sand3d as s3d

ARM_LENGTH = 80.0
BASE_RADIUS = 15.0
MID_RADIUS = 9.0
STEP_HEIGHT = ARM_LENGTH * 0.3
V_GROOVE_WIDTH = 8.0
V_GROOVE_DEPTH = 3.0
GROOVE_START = ARM_LENGTH * 0.2
GROOVE_END = ARM_LENGTH * 0.8
GROOVE_LENGTH = GROOVE_END - GROOVE_START
NUM_HOLES = 5
HOLE_SPACING = GROOVE_LENGTH / (NUM_HOLES + 1)
HOLE_DIAMETER = 4.0
CHAMFER_SIZE = 0.5
CUTTER_EXTRA = BASE_RADIUS
CUTTER_LENGTH = 2 * (BASE_RADIUS + CUTTER_EXTRA)
HOLE_CUTTER_LENGTH = 2 * (BASE_RADIUS + MID_RADIUS)

base = s3d.cylinder("arm", 2 * BASE_RADIUS, STEP_HEIGHT)
shaft = s3d.at(s3d.cylinder("shaft", 2 * MID_RADIUS, ARM_LENGTH - STEP_HEIGHT), z=STEP_HEIGHT)
arm = s3d.join(base, shaft)
groove_frame = s3d.Frame((0, GROOVE_START, 0), normal=(0, -1, 0), up=(0, 0, 1))
groove = s3d.extrude("groove cutter", s3d.poly([(BASE_RADIUS, -V_GROOVE_WIDTH / 2), (BASE_RADIUS - V_GROOVE_DEPTH, 0), (BASE_RADIUS, V_GROOVE_WIDTH / 2)]), GROOVE_LENGTH, on=groove_frame)
arm = s3d.cut(arm, groove)
hole_frame = s3d.Frame((0, 0, GROOVE_START + 3 * HOLE_SPACING), normal=(1, 0, 0), up=(0, 0, 1))
s3d.hole(arm, HOLE_DIAMETER, on=s3d.grid(1, NUM_HOLES, 0, HOLE_SPACING, on=hole_frame))