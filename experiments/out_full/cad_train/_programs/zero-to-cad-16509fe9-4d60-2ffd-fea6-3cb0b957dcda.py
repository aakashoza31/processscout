import sand3d as s3d

OUTER_DIAMETER = 60.0
KNOB_HEIGHT = 40.0
WALL_THICKNESS = 3.0
SHAFT_DIAMETER = 20.0
GROOVE_WIDTH = 4.0
GROOVE_DEPTH = 2.0
GROOVE_SPACING = 12.0
FIRST_GROOVE_Z = 10.0
FILLET_RADIUS = 5.0
BOTTOM_CHAMFER = 1.0

outer_radius = OUTER_DIAMETER / 2
shaft_radius = SHAFT_DIAMETER / 2
groove_radius = outer_radius - WALL_THICKNESS - GROOVE_WIDTH
second_groove_z = FIRST_GROOVE_Z + GROOVE_SPACING

profile = s3d.poly([
    (outer_radius - BOTTOM_CHAMFER, 0),
    (outer_radius, BOTTOM_CHAMFER),
    (outer_radius, KNOB_HEIGHT - FILLET_RADIUS),
    s3d.arc(center=(outer_radius - FILLET_RADIUS, KNOB_HEIGHT - FILLET_RADIUS), r=FILLET_RADIUS, start=0, end=90),
    (shaft_radius + FILLET_RADIUS, KNOB_HEIGHT),
    s3d.arc(center=(shaft_radius + FILLET_RADIUS, KNOB_HEIGHT - FILLET_RADIUS), r=FILLET_RADIUS, start=90, end=180),
    (shaft_radius, second_groove_z + GROOVE_DEPTH),
    (groove_radius, second_groove_z + GROOVE_DEPTH),
    (groove_radius, second_groove_z),
    (shaft_radius, second_groove_z),
    (shaft_radius, FIRST_GROOVE_Z + GROOVE_DEPTH),
    (groove_radius, FIRST_GROOVE_Z + GROOVE_DEPTH),
    (groove_radius, FIRST_GROOVE_Z),
    (shaft_radius, FIRST_GROOVE_Z),
    (shaft_radius, BOTTOM_CHAMFER),
    (shaft_radius + BOTTOM_CHAMFER, 0),
])
knob = s3d.revolve("knob", profile)