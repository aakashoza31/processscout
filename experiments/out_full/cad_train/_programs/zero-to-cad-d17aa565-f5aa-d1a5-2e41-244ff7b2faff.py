import sand3d as s3d

OUTER_RADIUS = 30.0
KNOB_HEIGHT = 20.0
SHAFT_RADIUS = 8.0
SHAFT_HEIGHT = 12.0
INNER_CAVITY_RADIUS = 6.0
SNAP_TAB_WIDTH = 10.0
SNAP_TAB_THICKNESS = 2.0
SNAP_TAB_HEIGHT = 8.0
HINGE_CUT_DEPTH = 1.5
CHAMFER_DIST = 0.5
OVERLAP = 0.2

x_offset = (SNAP_TAB_WIDTH - OVERLAP) / 2
body = s3d.at(s3d.cylinder("knob", OUTER_RADIUS * 2, KNOB_HEIGHT), x=-x_offset, z=SNAP_TAB_HEIGHT / 2)
shaft = s3d.at(s3d.cylinder("shaft", SHAFT_RADIUS * 2, SHAFT_HEIGHT), x=-x_offset, z=KNOB_HEIGHT + SNAP_TAB_HEIGHT / 2)
s3d.join(body, shaft)
s3d.hole(body, INNER_CAVITY_RADIUS * 2, depth=KNOB_HEIGHT)
tab_center_x = OUTER_RADIUS + SNAP_TAB_WIDTH / 2 - OVERLAP - x_offset
snap_tab = s3d.at(s3d.box("snap tab", SNAP_TAB_WIDTH, SNAP_TAB_THICKNESS, SNAP_TAB_HEIGHT), x=tab_center_x, z=0)
s3d.chamfer(snap_tab, CHAMFER_DIST, edges="all")
s3d.join(body, snap_tab)