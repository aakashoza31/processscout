import sand3d as s3d

KNOB_RADIUS = 30.0
KNOB_HEIGHT = 12.0
HUB_RADIUS = 6.0
SLOT_WIDTH = 4.0
SLOT_LENGTH = 10.0
SLOT_COUNT = 12
FILLET_RADIUS = 1.5
CHAMFER_DISTANCE = 0.8
TAB_WIDTH = 20.0
TAB_THICKNESS = 6.0
TAB_HEIGHT = 4.0
TAB_OFFSET = 8.0

knob = s3d.cylinder("ParametricKnob", 2 * KNOB_RADIUS, KNOB_HEIGHT)
s3d.hole(knob, 2 * HUB_RADIUS)
slot_tool = s3d.extrude("rounded slot cutter", s3d.rect(SLOT_WIDTH, SLOT_LENGTH, r=FILLET_RADIUS), KNOB_HEIGHT + TAB_HEIGHT)
s3d.cut(knob, s3d.at(slot_tool, on=s3d.ring(SLOT_COUNT, KNOB_RADIUS - SLOT_LENGTH / 2), z=-TAB_HEIGHT))
tab = s3d.extrude("Tab", s3d.rect(TAB_WIDTH, TAB_THICKNESS, r=FILLET_RADIUS), TAB_HEIGHT)
tab = s3d.at(tab, x=KNOB_RADIUS - TAB_OFFSET, z=KNOB_HEIGHT)
s3d.chamfer(tab, CHAMFER_DISTANCE, angle=30)
s3d.join(knob, tab)