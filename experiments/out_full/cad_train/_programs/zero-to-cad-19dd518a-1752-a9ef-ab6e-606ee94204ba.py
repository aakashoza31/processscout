import sand3d as s3d

OUTER_RADIUS = 30.0
CAP_HEIGHT = 20.0
WALL_THICKNESS = 5.0
GROOVE_WIDTH = 4.0
GROOVE_DEPTH = 2.0
THREAD_HOLE_DIAMETER = 5.0
THREAD_HOLE_DEPTH = 13.0
CHAMFER = 0.5
TAB_WIDTH = 10.0
TAB_HEIGHT = 5.0
TAB_THICKNESS = 2.0
VENT_SLOT_WIDTH = 2.0
VENT_SLOT_HEIGHT = 8.0
VENT_SLOT_SPACING = 12.0

inner_radius = OUTER_RADIUS - WALL_THICKNESS
cap = s3d.revolve("Cap", [(inner_radius, 0), (OUTER_RADIUS, 0), (OUTER_RADIUS, CAP_HEIGHT - GROOVE_DEPTH), (inner_radius + GROOVE_WIDTH, CAP_HEIGHT - GROOVE_DEPTH), (inner_radius + GROOVE_WIDTH, CAP_HEIGHT), (inner_radius, CAP_HEIGHT)])
cap = s3d.at(cap, x=-TAB_WIDTH / 4)
tab = s3d.box("LatchTab", TAB_WIDTH, TAB_HEIGHT, TAB_THICKNESS)
tab = s3d.at(tab, x=OUTER_RADIUS - TAB_WIDTH / 4, z=CAP_HEIGHT)
s3d.chamfer(tab, CHAMFER)
cap = s3d.join(cap, tab)
vent_depth = WALL_THICKNESS + 1
vent = s3d.box("VentCutter", VENT_SLOT_WIDTH, VENT_SLOT_HEIGHT, vent_depth)
vent = s3d.at(vent, x=OUTER_RADIUS - WALL_THICKNESS / 2 - TAB_WIDTH / 4, z=CAP_HEIGHT + TAB_THICKNESS - vent_depth)
vent_frames = s3d.grid(1, 2, 0, VENT_SLOT_SPACING)
cap = s3d.cut(cap, s3d.at(vent, on=vent_frames))