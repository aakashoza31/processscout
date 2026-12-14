import sand3d as s3d

OVERALL_HEIGHT = 40.0
SHAFT_BOTTOM_DIAMETER = 30.0
SHAFT_TOP_DIAMETER = 20.0
SHAFT_LENGTH = 25.0
KNOB_BODY_DIAMETER = 45.0
GROOVE_DEPTH = 2.0
GROOVE_OFFSET_FROM_SHAFT_TOP = 8.0
SLOT_WIDTH = 5.0
SLOT_HEIGHT = 12.0
SLOT_DEPTH = 3.0
EDGE_CHAMFER = 0.8

shaft_bottom_radius = SHAFT_BOTTOM_DIAMETER / 2
shaft_top_radius = SHAFT_TOP_DIAMETER / 2
knob_body_radius = KNOB_BODY_DIAMETER / 2
knob_body_height = OVERALL_HEIGHT - SHAFT_LENGTH
radius_at_groove = shaft_bottom_radius + (shaft_top_radius - shaft_bottom_radius) * (SHAFT_LENGTH - GROOVE_OFFSET_FROM_SHAFT_TOP) / SHAFT_LENGTH
groove_radius = radius_at_groove - 0.5
knob = s3d.revolve("Knob", [(0, 0), (shaft_bottom_radius, 0), (shaft_top_radius, SHAFT_LENGTH), (knob_body_radius, OVERALL_HEIGHT), (0, OVERALL_HEIGHT)])
slot = s3d.at(s3d.box("Slot cutter", SLOT_HEIGHT, SLOT_DEPTH + 2.0, SLOT_WIDTH), x=knob_body_radius - SLOT_DEPTH / 2, z=SHAFT_LENGTH + knob_body_height / 2)
s3d.cut(knob, slot)