import sand3d as s3d

OUTER_DIAMETER = 80
INNER_DIAMETER = 40
HOUSING_WALL = 5
LENGTH = 60
FLANGE_DIAMETER = 90
FLANGE_THICKNESS = 8
MOUNT_HOLE_DIAMETER = 6
MOUNT_HOLE_SPACING = 30
SHAFT_DIAMETER = 30
TOOTH_HEIGHT = 3
TOOTH_WIDTH = 6
NUM_SPLINES = 6
FILLET_RADIUS = 1
KEY_SLOT_WIDTH = 8
KEY_SLOT_DEPTH = 10

housing = s3d.tube("housing", OUTER_DIAMETER, INNER_DIAMETER, LENGTH)
flange = s3d.at(s3d.cylinder("flange", FLANGE_DIAMETER, FLANGE_THICKNESS), z=LENGTH)
s3d.join(housing, flange)
s3d.hole(housing, MOUNT_HOLE_DIAMETER, depth=FLANGE_THICKNESS, on=s3d.grid(2, 2, FLANGE_DIAMETER - MOUNT_HOLE_SPACING, FLANGE_DIAMETER - MOUNT_HOLE_SPACING).move(z=LENGTH))
tooth = s3d.extrude("spline tooth", s3d.rect(TOOTH_WIDTH, TOOTH_HEIGHT, r=FILLET_RADIUS), LENGTH)
teeth = s3d.at(tooth, x=INNER_DIAMETER / 2 + TOOTH_HEIGHT / 2, z=0, on=s3d.ring(NUM_SPLINES, 0))
s3d.join(housing, teeth)
keyway = s3d.box("keyway cutter", KEY_SLOT_WIDTH, KEY_SLOT_DEPTH, LENGTH)
keyway = s3d.at(keyway, x=INNER_DIAMETER / 2 + HOUSING_WALL / 2, z=0)
s3d.cut(housing, keyway)
