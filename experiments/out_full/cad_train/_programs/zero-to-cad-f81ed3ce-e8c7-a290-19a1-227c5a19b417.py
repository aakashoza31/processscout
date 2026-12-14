import sand3d as s3d

KNOB_OUTER_RADIUS = 30.0
KNOB_WALL_THICKNESS = 5.0
KNOB_TOTAL_HEIGHT = 20.0
GRIP_INSET_DEPTH = 3.0
TOP_CHAMFER = 0.8
BOTTOM_CHAMFER = 1.0

outer_inner_radius = KNOB_OUTER_RADIUS - KNOB_WALL_THICKNESS
bottom_inner_radius = KNOB_OUTER_RADIUS - KNOB_WALL_THICKNESS - 2.0
grip_inset_height = KNOB_TOTAL_HEIGHT * 0.6
profile = [
    (KNOB_OUTER_RADIUS - BOTTOM_CHAMFER, 0),
    (KNOB_OUTER_RADIUS, BOTTOM_CHAMFER),
    (KNOB_OUTER_RADIUS, KNOB_TOTAL_HEIGHT - TOP_CHAMFER),
    (KNOB_OUTER_RADIUS - TOP_CHAMFER, KNOB_TOTAL_HEIGHT),
    (outer_inner_radius + TOP_CHAMFER, KNOB_TOTAL_HEIGHT),
    (outer_inner_radius, KNOB_TOTAL_HEIGHT - TOP_CHAMFER),
    (outer_inner_radius, KNOB_TOTAL_HEIGHT - grip_inset_height),
    (bottom_inner_radius, KNOB_TOTAL_HEIGHT - grip_inset_height),
    (bottom_inner_radius, BOTTOM_CHAMFER),
    (bottom_inner_radius + BOTTOM_CHAMFER, 0),
]
knob = s3d.revolve("Knob", profile)