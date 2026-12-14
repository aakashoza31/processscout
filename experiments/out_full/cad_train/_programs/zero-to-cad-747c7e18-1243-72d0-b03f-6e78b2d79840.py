import sand3d as s3d

KNOB_OUTER_RADIUS = 30.0
KNOB_HEIGHT = 20.0
FLANGE_WIDTH = 60.0
FLANGE_DEPTH = 40.0
FLANGE_THICKNESS = 5.0
SHAFT_RADIUS = 8.0
SHAFT_HEIGHT = 12.0
GROOVE_WIDTH = 10.0
GROOVE_DEPTH = 3.0
HOLE_DIAMETER = 6.0
COUNTERSINK_ANGLE = 82.0
COUNTERSINK_DEPTH = 2.5
CHAMFER_DISTANCE = 0.8

body = s3d.at(s3d.cylinder("knob", KNOB_OUTER_RADIUS * 2, KNOB_HEIGHT), z=FLANGE_THICKNESS / 2)
flange = s3d.box("flange", FLANGE_WIDTH, FLANGE_DEPTH, FLANGE_THICKNESS)
body = s3d.join(body, flange)
shaft_straight_height = SHAFT_HEIGHT - CHAMFER_DISTANCE
shaft = s3d.at(s3d.cylinder("shaft", SHAFT_RADIUS * 2, shaft_straight_height), z=KNOB_HEIGHT + FLANGE_THICKNESS / 2)
top = s3d.at(s3d.cone("shaft top", SHAFT_RADIUS * 2, CHAMFER_DISTANCE, d2=2 * (SHAFT_RADIUS - CHAMFER_DISTANCE)), z=KNOB_HEIGHT + FLANGE_THICKNESS / 2 + shaft_straight_height)
body = s3d.join(body, shaft, top)
groove_height = KNOB_HEIGHT * 0.6
groove_cutter = s3d.at(s3d.box("groove cutter", GROOVE_DEPTH + FLANGE_THICKNESS, GROOVE_WIDTH, groove_height), x=KNOB_OUTER_RADIUS - GROOVE_DEPTH / 2, z=FLANGE_THICKNESS / 2 + (KNOB_HEIGHT - groove_height) / 2)
s3d.cut(body, groove_cutter)