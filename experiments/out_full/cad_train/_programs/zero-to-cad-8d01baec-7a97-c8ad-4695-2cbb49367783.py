import sand3d as s3d

KNOB_BODY_RADIUS = 25.0
KNOB_BODY_HEIGHT = 15.0
SHAFT_RADIUS = 5.0
SHAFT_HEIGHT = 8.0
HOLE_DIAMETER = 3.0
HOLE_COUNT = 6
TOP_CHAMFER = 1.0
HOLE_PATTERN_RADIUS = KNOB_BODY_RADIUS - 5.0
TAB_WIDTH = 12.0
TAB_HEIGHT = 4.0
TAB_THICKNESS = 3.0

base = s3d.cylinder("knob body", 2 * KNOB_BODY_RADIUS, KNOB_BODY_HEIGHT)
shaft = s3d.at(s3d.cylinder("shaft", 2 * SHAFT_RADIUS, SHAFT_HEIGHT), z=KNOB_BODY_HEIGHT)
shaft = s3d.chamfer(shaft, TOP_CHAMFER, edges="top", angle=30)
tab = s3d.at(s3d.box("mounting tab", TAB_WIDTH, TAB_HEIGHT, TAB_THICKNESS), x=KNOB_BODY_RADIUS + TAB_THICKNESS / 2, z=KNOB_BODY_HEIGHT / 2)
base = s3d.join(base, shaft, tab)
s3d.hole(base, HOLE_DIAMETER, on=s3d.ring(HOLE_COUNT, HOLE_PATTERN_RADIUS))