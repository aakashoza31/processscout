import sand3d as s3d

KNOB_OUTER_RADIUS = 25.0
KNOB_HEIGHT = 30.0
SHAFT_RADIUS = 8.0
SHAFT_LENGTH = 12.0
DETENT_ANGLE = 30.0
DETENT_WIDTH = 10.0
DETENT_DEPTH = 3.0
KNURL_PITCH = 12.0
KNURL_DEPTH = 1.5
KNURL_WIDTH = 1.0
KNURL_HEIGHT = 2.0
CHAMFER_SIZE = 0.8

knob = s3d.cylinder("Knob", KNOB_OUTER_RADIUS * 2, KNOB_HEIGHT)
shaft = s3d.cylinder("Shaft", SHAFT_RADIUS * 2, SHAFT_LENGTH)
s3d.join(knob, shaft)
detent_tool = s3d.box("Detent cutter", DETENT_DEPTH, DETENT_WIDTH, KNOB_HEIGHT)
detent_tool = s3d.at(detent_tool, x=KNOB_OUTER_RADIUS - DETENT_DEPTH / 2, y=0, z=0, rz=DETENT_ANGLE)
s3d.cut(knob, detent_tool)
s3d.chamfer(knob, CHAMFER_SIZE, edges="top")
knurl_tool = s3d.box("Knurl cutter", KNURL_DEPTH, KNURL_WIDTH, KNURL_HEIGHT)
knurl_frames = s3d.ring(30, KNOB_OUTER_RADIUS - KNURL_DEPTH / 2)
knurl_tools = s3d.at(knurl_tool, on=knurl_frames, z=KNOB_HEIGHT / 2 - KNURL_HEIGHT / 2)
s3d.cut(knob, knurl_tools)