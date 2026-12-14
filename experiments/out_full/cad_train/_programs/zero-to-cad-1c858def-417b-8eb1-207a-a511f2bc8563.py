import sand3d as s3d

KNOB_BODY_RADIUS = 20.0
KNOB_BODY_HEIGHT = 30.0
TOP_FILLET_RADIUS = 5.0
CABLE_HOLE_RADIUS = 4.0
KNURL_HEIGHT = 6.0
KNURL_WIDTH = 3.0
KNURL_DEPTH = 2.0
KNURL_COUNT = 12
KNURL_START_Z = 10.0
BOTTOM_CHAMFER = 0.8

body = s3d.cylinder("Knob", 2 * KNOB_BODY_RADIUS, KNOB_BODY_HEIGHT)
s3d.hole(body, 2 * CABLE_HOLE_RADIUS)
knurl_tool = s3d.extrude("knurl cutter", s3d.rect(KNURL_WIDTH, KNURL_DEPTH), KNURL_HEIGHT)
knurl_frames = s3d.ring(KNURL_COUNT, KNOB_BODY_RADIUS - KNURL_DEPTH / 2).move(z=KNURL_START_Z - KNURL_HEIGHT / 2)
knurl_tools = s3d.at(knurl_tool, on=knurl_frames)
s3d.cut(body, knurl_tools)