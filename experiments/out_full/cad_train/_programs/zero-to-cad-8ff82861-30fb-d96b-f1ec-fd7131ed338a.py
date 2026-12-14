import sand3d as s3d

ARM_LENGTH = 80.0
ARM_WIDTH = 15.0
ARM_THICKNESS = 8.0
HOLE_DIAMETER = 5.0
HOLE_SPACING = 25.0
CHAMFER_DIST = 1.0
POCKET_WIDTH = 20.0
POCKET_DEPTH = 4.0
SLOT_WIDTH = 6.0
CENTER_GAP = 10.0
CUTOUT_WIDTH = 4.0
CUTOUT_DEPTH = 4.5
CUTOUT_SPACING = 15.0
NUM_CUTOUTS = 3

cross = s3d.extrude("cross", s3d.rect(ARM_WIDTH, ARM_LENGTH), ARM_THICKNESS)
s3d.join(cross, s3d.extrude("horizontal_arm", s3d.rect(ARM_LENGTH, ARM_WIDTH), ARM_THICKNESS))
s3d.pocket(cross, s3d.rect(POCKET_WIDTH, POCKET_WIDTH), depth=POCKET_DEPTH)
s3d.pocket(cross, s3d.rect(SLOT_WIDTH, ARM_LENGTH - 2 * CENTER_GAP), depth=ARM_THICKNESS)
s3d.hole(cross, HOLE_DIAMETER, on=s3d.grid(3, 1, HOLE_SPACING))
s3d.hole(cross, HOLE_DIAMETER, on=s3d.grid(1, 3, 0, HOLE_SPACING))
for x in (-ARM_LENGTH / 2, ARM_LENGTH / 2):
    notches_x = s3d.at(s3d.box("x_notch", ARM_THICKNESS * 2, CUTOUT_WIDTH, CUTOUT_DEPTH), on=s3d.grid(1, NUM_CUTOUTS, 0, CUTOUT_SPACING).move(x=x, z=ARM_THICKNESS - CUTOUT_DEPTH))
    s3d.cut(cross, notches_x)
for y in (-ARM_LENGTH / 2, ARM_LENGTH / 2):
    notches_y = s3d.at(s3d.box("y_notch", CUTOUT_WIDTH, ARM_THICKNESS * 2, CUTOUT_DEPTH), on=s3d.grid(NUM_CUTOUTS, 1, CUTOUT_SPACING).move(y=y, z=ARM_THICKNESS - CUTOUT_DEPTH))
    s3d.cut(cross, notches_y)
s3d.chamfer(cross, CHAMFER_DIST, edges="side")