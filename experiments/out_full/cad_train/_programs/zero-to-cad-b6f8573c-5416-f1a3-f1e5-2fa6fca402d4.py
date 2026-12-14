import sand3d as s3d
CORE_LENGTH = 40.0
CORE_WIDTH = 40.0
CORE_THICKNESS = 10.0
ARM_LENGTH = 30.0
ARM_WIDTH = CORE_WIDTH
ARM_THICKNESS = CORE_THICKNESS
HOLE_DIAMETER = 4.0
HOLE_SPACING = 8.0
HOLE_ROWS = 1
HOLE_COLUMNS = 3
FILLET_RADIUS = 2.0

def make_arm(x, y, rz):
    arm = s3d.extrude("arm", s3d.rect(ARM_LENGTH, ARM_WIDTH, r=FILLET_RADIUS), ARM_THICKNESS)
    arm = s3d.at(arm, x=x, y=y, z=0, rz=rz)
    if rz == 0:
        frame = s3d.Frame((x - ARM_LENGTH / 2, y, CORE_THICKNESS / 2), normal=(-1, 0, 0), up=(0, 0, 1))
    else:
        frame = s3d.Frame((x, y - ARM_LENGTH / 2, CORE_THICKNESS / 2), normal=(0, -1, 0), up=(0, 0, 1))
    s3d.hole(arm, HOLE_DIAMETER, on=s3d.grid(HOLE_COLUMNS, HOLE_ROWS, HOLE_SPACING, 0, on=frame))
    return arm

core = s3d.box("core", CORE_LENGTH, CORE_WIDTH, CORE_THICKNESS)
px = make_arm(CORE_LENGTH / 2 + ARM_LENGTH / 2, 0, 0)
mx = make_arm(-CORE_LENGTH / 2 - ARM_LENGTH / 2, 0, 0)
py = make_arm(0, CORE_WIDTH / 2 + ARM_LENGTH / 2, 90)
my = make_arm(0, -CORE_WIDTH / 2 - ARM_LENGTH / 2, 90)
s3d.join(core, px, mx, py, my)