import sand3d as s3d
SHAFT_DIAMETER = 30.0
SHAFT_LENGTH = 80.0
KEYWAY_WIDTH = 8.0
KEYWAY_DEPTH = 6.0
KEYWAY_LENGTH = 30.0
FLANGE_DIAMETER = 60.0
FLANGE_THICKNESS = 10.0
SET_SCREW_DIAMETER = 4.0
CHAMFER_SIZE = 1.0
shaft = s3d.cylinder("shaft", SHAFT_DIAMETER, SHAFT_LENGTH - CHAMFER_SIZE)
cap = s3d.cone("top chamfer", SHAFT_DIAMETER, CHAMFER_SIZE, d2=SHAFT_DIAMETER - 2 * CHAMFER_SIZE)
cap = s3d.at(cap, z=SHAFT_LENGTH - CHAMFER_SIZE)
s3d.join(shaft, cap)
flange = s3d.cylinder("flange", FLANGE_DIAMETER, FLANGE_THICKNESS)
flange = s3d.at(flange, z=SHAFT_LENGTH / 2)
s3d.join(shaft, flange)
s3d.hole(shaft, SET_SCREW_DIAMETER, depth=SHAFT_LENGTH / 2, on=shaft.face("top"))
keyway = s3d.box("keyway tool", KEYWAY_DEPTH, KEYWAY_LENGTH, KEYWAY_WIDTH / 2)
keyway = s3d.at(keyway, x=SHAFT_DIAMETER / 2 - KEYWAY_DEPTH / 2, y=-KEYWAY_LENGTH / 2, z=KEYWAY_WIDTH / 4)
s3d.cut(shaft, keyway)