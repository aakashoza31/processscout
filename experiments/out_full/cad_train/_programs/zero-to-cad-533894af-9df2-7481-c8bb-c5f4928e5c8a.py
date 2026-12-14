import sand3d as s3d
KNOB_DIAMETER = 50.0
KNOB_HEIGHT = 30.0
SHAFT_DIAMETER = 20.0
SHAFT_LENGTH = 20.0
THREAD_CLEARANCE = 1.0
KNURL_WIDTH = 2.0
KNURL_SPACING_DEG = 120.0
KNURL_DEPTH = 1.0
CLIP_THICKNESS = 3.0
CLIP_HEIGHT_FRACTION = 0.6
FILLET_RADIUS = 2.0
knob_radius = KNOB_DIAMETER / 2.0
thread_radius = SHAFT_DIAMETER / 2.0 - THREAD_CLEARANCE / 2.0
clip_height = KNOB_HEIGHT * CLIP_HEIGHT_FRACTION
slot_depth = knob_radius * 2.0
slot_bottom = KNOB_HEIGHT / 2.0
slot_x = knob_radius - CLIP_THICKNESS / 2.0
knob = s3d.cylinder("Knob", KNOB_DIAMETER, KNOB_HEIGHT)
knurls = s3d.at(s3d.cylinder("Knurl", KNURL_WIDTH, KNOB_HEIGHT), on=s3d.ring(3, knob_radius - KNURL_DEPTH / 2.0))
s3d.join(knob, knurls)
s3d.cut(knob, s3d.at(s3d.box("ClipSlot", CLIP_THICKNESS, clip_height, slot_depth), x=slot_x, z=slot_bottom))
s3d.cut(knob, s3d.cylinder("SocketTool", thread_radius * 2.0, SHAFT_LENGTH))
s3d.fillet(knob, FILLET_RADIUS, edges="top")