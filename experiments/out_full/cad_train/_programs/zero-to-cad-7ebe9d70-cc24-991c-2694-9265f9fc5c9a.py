import sand3d as s3d

OVERALL_SIZE = 80.0
ARM_WIDTH = 20.0
ARM_THICKNESS = 12.0
HUB_DIAMETER = 30.0
LATTICE_SPACING = 10.0
LATTICE_RADIUS = 2.0
SNAP_CAVITY_WIDTH = 12.0
SNAP_CAVITY_THICKNESS = 6.0
SNAP_CAVITY_DEPTH = 8.0
CHAMFER_SIZE = 1.0

base = s3d.extrude("cross", s3d.rect(OVERALL_SIZE, ARM_WIDTH), ARM_THICKNESS)
s3d.join(base, s3d.extrude("vertical arm", s3d.rect(ARM_WIDTH, OVERALL_SIZE), ARM_THICKNESS))
s3d.join(base, s3d.cylinder("hub", HUB_DIAMETER, ARM_THICKNESS))
s3d.chamfer(base, CHAMFER_SIZE, edges="top")
s3d.hole(base, 2 * LATTICE_RADIUS, on=s3d.grid(4, 4, LATTICE_SPACING, LATTICE_SPACING).move(x=5.0, y=5.0))
notch_height = SNAP_CAVITY_DEPTH + 2 * CHAMFER_SIZE
notch_bottom = ARM_THICKNESS - SNAP_CAVITY_DEPTH / 2 - notch_height / 2
notch_x = OVERALL_SIZE / 2 - SNAP_CAVITY_DEPTH / 2
horizontal_notches = s3d.at(s3d.box("horizontal notch tool", SNAP_CAVITY_WIDTH, SNAP_CAVITY_THICKNESS, notch_height), x=notch_x, z=notch_bottom)
mirrored_horizontal = s3d.transform(s3d.copy(horizontal_notches), mirror="x")
vertical_notches = s3d.at(s3d.box("vertical notch tool", SNAP_CAVITY_THICKNESS, SNAP_CAVITY_WIDTH, notch_height), x=0, y=notch_x, z=notch_bottom)
mirrored_vertical = s3d.transform(s3d.copy(vertical_notches), mirror="y")
s3d.cut(base, horizontal_notches, mirrored_horizontal, vertical_notches, mirrored_vertical)