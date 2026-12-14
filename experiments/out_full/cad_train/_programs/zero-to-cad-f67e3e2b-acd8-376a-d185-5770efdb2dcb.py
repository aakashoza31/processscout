import sand3d as s3d

KNOB_OUTER_RADIUS = 25.0
KNOB_HEIGHT = 12.0
FLANGE_OUTER_RADIUS = 35.0
FLANGE_HEIGHT = 4.0
CENTRAL_TAB_RADIUS = 10.0
CENTRAL_TAB_HEIGHT = 6.0
RIM_CHAMFER = 1.0
GRIP_CUT_WIDTH = 4.0
GRIP_CUT_DEPTH = 3.0
GRIP_CUT_COUNT = 8

tab_straight_height = CENTRAL_TAB_HEIGHT - RIM_CHAMFER
tab_top_radius = CENTRAL_TAB_RADIUS - RIM_CHAMFER
grip_pattern_radius = KNOB_OUTER_RADIUS - GRIP_CUT_WIDTH / 2
cutter_depth = KNOB_HEIGHT

base = s3d.at(s3d.cylinder("Base", 2 * KNOB_OUTER_RADIUS, KNOB_HEIGHT), z=FLANGE_HEIGHT)
flange = s3d.cylinder("Flange", 2 * FLANGE_OUTER_RADIUS, FLANGE_HEIGHT)
s3d.join(base, flange)
tab = s3d.at(s3d.cylinder("CentralTab", 2 * CENTRAL_TAB_RADIUS, tab_straight_height), z=FLANGE_HEIGHT + KNOB_HEIGHT)
taper = s3d.at(s3d.cone("TabChamfer", 2 * CENTRAL_TAB_RADIUS, RIM_CHAMFER, d2=2 * tab_top_radius), z=FLANGE_HEIGHT + KNOB_HEIGHT + tab_straight_height)
s3d.join(base, tab, taper)
cutter = s3d.at(s3d.box("GripCut", GRIP_CUT_WIDTH, GRIP_CUT_DEPTH, cutter_depth), z=FLANGE_HEIGHT)
s3d.cut(base, s3d.at(cutter, on=s3d.ring(GRIP_CUT_COUNT, grip_pattern_radius)))