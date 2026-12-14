import sand3d as s3d

COUPLING_OUTER_RADIUS = 40.0
COUPLING_LENGTH = 60.0
BORE_START_RADIUS = 12.0
BORE_END_RADIUS = 7.0
TAB_WIDTH = 12.0
TAB_THICKNESS = 5.0
TAB_HEIGHT = 8.0
NUMBER_OF_TABS = 4
MOUNTING_HOLE_DIAMETER = 4.0
VENT_SLOT_WIDTH = 20.0
VENT_SLOT_HEIGHT = 6.0
VENT_SLOT_DEPTH = 3.0
TAB_OVERLAP = 0.5

housing = s3d.cylinder("coupling", 2 * COUPLING_OUTER_RADIUS, COUPLING_LENGTH)
bore = s3d.revolve("tapered_bore", [(0, 0), (BORE_START_RADIUS, 0), (BORE_END_RADIUS, COUPLING_LENGTH), (0, COUPLING_LENGTH)])
s3d.cut(housing, bore)
tab_center_radius = COUPLING_OUTER_RADIUS - TAB_THICKNESS / 2 + TAB_OVERLAP
tab_frames = s3d.ring(NUMBER_OF_TABS, tab_center_radius, start=90)
tab = s3d.box("mounting_tab", TAB_WIDTH, TAB_THICKNESS, TAB_HEIGHT)
s3d.hole(tab, MOUNTING_HOLE_DIAMETER)
tabs = s3d.at(tab, on=tab_frames, z=COUPLING_LENGTH / 2 - TAB_HEIGHT / 2, rz=-90)
s3d.join(housing, tabs)
vent = s3d.box("vent_slot", VENT_SLOT_WIDTH, VENT_SLOT_DEPTH, VENT_SLOT_HEIGHT)
vent = s3d.at(vent, y=COUPLING_OUTER_RADIUS - VENT_SLOT_DEPTH / 2, z=COUPLING_LENGTH / 2 - VENT_SLOT_HEIGHT / 2)
s3d.cut(housing, vent)