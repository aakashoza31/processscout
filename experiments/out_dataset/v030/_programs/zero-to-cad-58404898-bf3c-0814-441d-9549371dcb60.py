import sand3d as s3d

KNOB_BODY_DIAMETER = 60
KNOB_BODY_LENGTH = 30
WALL_THICKNESS = 2
TAB_WIDTH = 12
TAB_HEIGHT = 8
TAB_LENGTH = 10
TAB_NOTCH_DEPTH = 2
SET_SCREW_DIAMETER = 2.5
SET_SCREW_DEPTH = 5
OUTER_CHAMFER = 1
INNER_FILLET = 1.5

knob = s3d.cylinder("knob", KNOB_BODY_DIAMETER, KNOB_BODY_LENGTH)
s3d.chamfer(knob, OUTER_CHAMFER, edges="top bottom", angle=30)
tab = s3d.at(s3d.box("tab", TAB_WIDTH, TAB_HEIGHT, TAB_LENGTH), x=KNOB_BODY_DIAMETER / 2 + TAB_LENGTH / 2, y=0, z=0)
s3d.join(knob, tab)
notch_cut_length = TAB_LENGTH / 2
notch_width = TAB_WIDTH - 2 * WALL_THICKNESS
notch = s3d.at(s3d.box("notch", notch_cut_length + WALL_THICKNESS, notch_width, TAB_NOTCH_DEPTH), x=KNOB_BODY_DIAMETER / 2 + TAB_LENGTH - notch_cut_length / 2, y=TAB_WIDTH / 2, z=TAB_LENGTH / 2)
s3d.cut(knob, notch)
s3d.hole(knob, SET_SCREW_DIAMETER, depth=SET_SCREW_DEPTH, on=(0, 0, KNOB_BODY_LENGTH))
