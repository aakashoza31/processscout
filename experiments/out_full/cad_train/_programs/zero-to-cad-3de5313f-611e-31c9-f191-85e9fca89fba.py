import sand3d as s3d

HUB_LENGTH = 30.0
HUB_WIDTH = 20.0
ARM_LENGTH = 40.0
ARM_WIDTH = 12.0
THICKNESS = 5.0
BACK_PLATE_THICKNESS = 2.0
RIB_HEIGHT = 3.0
RIB_WIDTH = 6.0
RIB_SPACING = 20.0
HOLE_DIAMETER = 4.0
HOLE_COLS = 3
HOLE_ROWS = 2
HOLE_SPACING_X = 8.0
HOLE_SPACING_Y = 8.0
CHAMFER_DIST = 1.0

OVERALL_LENGTH = HUB_LENGTH + 2 * ARM_LENGTH
OVERALL_WIDTH = HUB_WIDTH + 2 * ARM_WIDTH

def rib(y):
    return s3d.at(s3d.box("rib", OVERALL_LENGTH, RIB_WIDTH, RIB_HEIGHT), y=y)

plate = s3d.at(s3d.box("hub", HUB_LENGTH, HUB_WIDTH, THICKNESS), z=BACK_PLATE_THICKNESS)
arm_x = s3d.at(s3d.box("arm_x", ARM_LENGTH, ARM_WIDTH, THICKNESS), x=HUB_LENGTH/2 + ARM_LENGTH/2, z=BACK_PLATE_THICKNESS)
arm_x_other = s3d.transform(s3d.copy(arm_x), mirror="x")
arm_y = s3d.at(s3d.box("arm_y", ARM_LENGTH, ARM_WIDTH, THICKNESS), y=HUB_WIDTH/2 + ARM_WIDTH/2, z=BACK_PLATE_THICKNESS)
arm_y_other = s3d.transform(s3d.copy(arm_y), mirror="y")
s3d.join(plate, arm_x, arm_x_other, arm_y, arm_y_other)
back = s3d.box("back_plate", OVERALL_LENGTH, OVERALL_WIDTH, BACK_PLATE_THICKNESS)
s3d.join(plate, back)
rib_a = rib(-RIB_SPACING/2)
rib_b = rib(RIB_SPACING/2)
s3d.join(plate, rib_a, rib_b)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(HOLE_COLS, HOLE_ROWS, HOLE_SPACING_X, HOLE_SPACING_Y))