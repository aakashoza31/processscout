import sand3d as s3d
KNOB_DIAMETER = 60.0
KNOB_HEIGHT = 30.0
SHAFT_DIAMETER = 20.0
SHAFT_LENGTH = 15.0
POCKET_WIDTH = 30.0
POCKET_DEPTH = 5.0
SET_SCREW_DIAMETER = 5.0
SET_SCREW_DEPTH = 12.0
CHAMFER_SIZE = 2.0
RIB_HEIGHT = 8.0
RIB_THICKNESS = 3.0
RIB_COUNT = 4
body = s3d.cylinder("body", KNOB_DIAMETER, KNOB_HEIGHT)
shaft = s3d.cylinder("shaft", SHAFT_DIAMETER, SHAFT_LENGTH - CHAMFER_SIZE)
shaft = s3d.at(shaft, z=-SHAFT_LENGTH)
bevel = s3d.cone("shaft bevel", SHAFT_DIAMETER - 2 * CHAMFER_SIZE, CHAMFER_SIZE, d2=SHAFT_DIAMETER)
bevel = s3d.at(bevel, z=-SHAFT_LENGTH)
s3d.join(body, shaft, bevel)
rib = s3d.box("rib", RIB_THICKNESS, RIB_HEIGHT, KNOB_HEIGHT)
ribs = s3d.at(rib, on=s3d.ring(RIB_COUNT, KNOB_DIAMETER / 2 - RIB_THICKNESS / 2))
s3d.join(body, ribs)
pocket = s3d.box("pocket tool", POCKET_WIDTH, POCKET_WIDTH, POCKET_DEPTH + CHAMFER_SIZE)
pocket = s3d.at(pocket, z=KNOB_HEIGHT - POCKET_DEPTH)
s3d.cut(body, pocket)
hole_tool = s3d.cylinder("side hole tool", SET_SCREW_DIAMETER, SET_SCREW_DEPTH)
hole_tool = s3d.at(hole_tool, x=KNOB_DIAMETER / 2 - SET_SCREW_DEPTH / 2, z=KNOB_HEIGHT / 2, ry=90)
s3d.cut(body, hole_tool)