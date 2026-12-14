import sand3d as s3d
KNOB_DIAMETER = 80
KNOB_LENGTH = 30
WALL_THICKNESS = 2
SHAFT_DIAMETER = 20
SHAFT_LENGTH = 12
SLOT_WIDTH = 5
SLOT_LENGTH = 20
FRONT_BEVEL = 2
EDGE_CHAMFER = 0.5
body = s3d.cylinder("Knob", KNOB_DIAMETER, KNOB_LENGTH)
cavity = s3d.at(s3d.cylinder("Cavity cutter", KNOB_DIAMETER - 2 * WALL_THICKNESS, SHAFT_LENGTH), z=KNOB_LENGTH - SHAFT_LENGTH)
s3d.cut(body, cavity)
s3d.hole(body, SHAFT_DIAMETER, depth=KNOB_LENGTH)
slot = s3d.at(s3d.box("Limit switch slot", KNOB_DIAMETER, SLOT_WIDTH, SLOT_LENGTH), z=(KNOB_LENGTH - SLOT_LENGTH) / 2)
s3d.cut(body, slot)
s3d.chamfer(body, EDGE_CHAMFER, angle=30)