import sand3d as s3d

OUTER_DIAMETER = 60.0
OUTER_RADIUS = 30.0
TAB_WIDTH = 20.0
TAB_HEIGHT = 10.0
SPACER_HEIGHT = 30.0
POCKET_DIAMETER = 25.0
POCKET_DEPTH = 15.0
KEYWAY_WIDTH = 8.0
KEYWAY_DEPTH = 12.0
FLANGE_HEIGHT = 5.0
FLANGE_EXTENSION = 10.0
CHAMFER_DISTANCE = 2.0
TOP_FILLET_RADIUS = 3.0

spacer = s3d.cylinder("Spacer", OUTER_DIAMETER, SPACER_HEIGHT)
flange = s3d.at(s3d.cylinder("Flange", OUTER_DIAMETER + 2 * FLANGE_EXTENSION, FLANGE_HEIGHT), z=SPACER_HEIGHT)
spacer = s3d.join(spacer, flange)
pocket = s3d.cylinder("Pocket cutter", POCKET_DIAMETER, POCKET_DEPTH)
spacer = s3d.cut(spacer, pocket)
keyway_center_x = OUTER_RADIUS - KEYWAY_DEPTH / 2
keyway = s3d.at(s3d.box("Keyway", KEYWAY_WIDTH, SPACER_HEIGHT, SPACER_HEIGHT + 1), x=keyway_center_x, z=-0.5)
spacer = s3d.cut(spacer, keyway)
s3d.fillet(spacer, TOP_FILLET_RADIUS)
s3d.chamfer(spacer, CHAMFER_DISTANCE, angle=30)