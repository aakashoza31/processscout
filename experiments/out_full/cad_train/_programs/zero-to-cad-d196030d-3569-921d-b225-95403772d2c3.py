import sand3d as s3d

KNOB_RADIUS = 30.0
KNOB_LENGTH = 20.0
DETENT_DEPTH = 2.5
GROOVE_WIDTH = 3.0
GROOVE_Z = 12.0
FILLET_RADIUS = 1.0
TAB_WIDTH = 8.0
TAB_HEIGHT = 10.0
TAB_LENGTH = 6.0
TAB_OFFSET_ANGLE = 45.0

knob = s3d.cylinder("Knob", KNOB_RADIUS * 2, KNOB_LENGTH)
s3d.fillet(knob, FILLET_RADIUS, edges="bottom")
groove_tool = s3d.cylinder("groove tool", (KNOB_RADIUS - DETENT_DEPTH) * 2, GROOVE_WIDTH + KNOB_LENGTH)
groove_tool = s3d.at(groove_tool, z=GROOVE_Z - (GROOVE_WIDTH + KNOB_LENGTH))
s3d.cut(knob, groove_tool)
tab = s3d.box("tab", TAB_WIDTH, TAB_HEIGHT, TAB_LENGTH)
tab = s3d.at(tab, x=KNOB_RADIUS, z=KNOB_LENGTH / 2 + TAB_LENGTH / 2, rz=TAB_OFFSET_ANGLE)
s3d.join(knob, tab)