import sand3d as s3d

OUTER_DIAMETER = 60.0
INNER_DIAMETER = 30.0
LENGTH = 70.0
FLANGE_DIAMETER = 80.0
FLANGE_THICKNESS = 8.0
BOLT_HOLE_DIAMETER = 5.0
MOUNT_OFFSET = 8.0
KEYWAY_WIDTH = 6.0
KEYWAY_DEPTH = 8.0
CHAMFER_SIZE = 2.0
POCKET_WIDTH = 30.0
POCKET_LENGTH = 40.0
POCKET_DEPTH = 5.0

body = s3d.at(s3d.cylinder("body", OUTER_DIAMETER, LENGTH), z=FLANGE_THICKNESS)
bottom_flange = s3d.cylinder("bottom flange", FLANGE_DIAMETER, FLANGE_THICKNESS)
top_flange = s3d.at(s3d.cylinder("top flange", FLANGE_DIAMETER, FLANGE_THICKNESS), z=LENGTH + FLANGE_THICKNESS)
s3d.join(body, bottom_flange, top_flange)
s3d.hole(body, INNER_DIAMETER)
s3d.hole(body, BOLT_HOLE_DIAMETER, on=s3d.ring(4, FLANGE_DIAMETER / 2 - MOUNT_OFFSET))
keyway = s3d.at(s3d.box("keyway cutter", KEYWAY_DEPTH, KEYWAY_WIDTH, LENGTH), x=OUTER_DIAMETER / 2, z=FLANGE_THICKNESS - LENGTH / 2)
s3d.cut(body, keyway)
pocket = s3d.at(s3d.box("pocket cutter", POCKET_WIDTH, POCKET_LENGTH, POCKET_DEPTH), z=LENGTH + FLANGE_THICKNESS - POCKET_DEPTH)
s3d.cut(body, pocket)
s3d.chamfer(body, CHAMFER_SIZE, edges="top bottom")