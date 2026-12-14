import sand3d as s3d

KNOB_OUTER_RADIUS = 30.0
KNOB_BASE_HEIGHT = 15.0
KNOB_TAB_WIDTH = 10.0
KNOB_TAB_HEIGHT = 5.0
SHAFT_RADIUS = 8.0
SHAFT_HEIGHT = 12.0
RING_COUNT = 3
RING_THICKNESS = 2.0
RING_GAP = 2.0
RING_DEPTH = 4.0
FILLET_RADIUS = 0.8
TAB_EXTRUSION = 2.0
CUTTER_EXTRA_DEPTH = KNOB_BASE_HEIGHT + SHAFT_HEIGHT + TAB_EXTRUSION

knob = s3d.cylinder("Knob", 2 * KNOB_OUTER_RADIUS, KNOB_BASE_HEIGHT)
tab = s3d.at(s3d.box("Tab", KNOB_TAB_WIDTH, KNOB_TAB_HEIGHT, TAB_EXTRUSION), z=KNOB_BASE_HEIGHT)
s3d.join(knob, tab)
shaft = s3d.at(s3d.cylinder("Shaft", 2 * SHAFT_RADIUS, SHAFT_HEIGHT), z=KNOB_BASE_HEIGHT + TAB_EXTRUSION)
s3d.join(knob, shaft)

def groove(outer_d, inner_d):
    return s3d.at(s3d.tube("Ring groove", outer_d, inner_d, RING_DEPTH), x=0, z=KNOB_BASE_HEIGHT - RING_DEPTH / 2, ry=90)

s3d.cut(knob, [groove(2 * (KNOB_OUTER_RADIUS - i * (RING_THICKNESS + RING_GAP)), 2 * (KNOB_OUTER_RADIUS - i * (RING_THICKNESS + RING_GAP) - RING_THICKNESS)) for i in range(RING_COUNT)])
s3d.fillet(knob, FILLET_RADIUS, edges="bottom")