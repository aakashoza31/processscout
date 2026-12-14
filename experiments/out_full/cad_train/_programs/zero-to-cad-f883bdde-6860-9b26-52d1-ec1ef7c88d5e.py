import sand3d as s3d

PLATE_WIDTH = 100
PLATE_HEIGHT = 70
PLATE_THICKNESS = 5
CORNER_RADIUS = 2.0
VENT_OVAL_WIDTH = 12
VENT_OVAL_HEIGHT = 6
VENT_ROWS = 4
VENT_COLS = 6
VENT_SPACING_X = 14
VENT_SPACING_Y = 12
TAB_WIDTH = 15
TAB_HEIGHT = 30
TAB_THICKNESS = PLATE_THICKNESS
MOUNT_HOLE_DIA = 5
MOUNT_HOLE_OFFSET = 10
RIB_WIDTH = 8
RIB_HEIGHT = 20
RIB_DEPTH = 1
RIB_SPACING = 20

plate = s3d.extrude("plate", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT, r=CORNER_RADIUS), PLATE_THICKNESS)
tab_x = PLATE_WIDTH / 2 + TAB_WIDTH / 2
left_tab = s3d.at(s3d.box("left tab", TAB_WIDTH, TAB_HEIGHT, TAB_THICKNESS), x=-tab_x, y=0, z=PLATE_THICKNESS / 2)
right_tab = s3d.at(s3d.box("right tab", TAB_WIDTH, TAB_HEIGHT, TAB_THICKNESS), x=tab_x, y=0, z=PLATE_THICKNESS / 2)
s3d.join(plate, left_tab, right_tab)
vent_frames = s3d.grid(VENT_COLS, VENT_ROWS, VENT_SPACING_X, VENT_SPACING_Y).move(x=-PLATE_WIDTH / 2 + VENT_SPACING_X + (VENT_COLS - 1) * VENT_SPACING_X / 2, y=-PLATE_HEIGHT / 2 + VENT_SPACING_Y + (VENT_ROWS - 1) * VENT_SPACING_Y / 2)
vent_tool = s3d.extrude("vent tool", s3d.ellipse(VENT_OVAL_WIDTH, VENT_OVAL_HEIGHT), PLATE_THICKNESS + RIB_DEPTH)
s3d.cut(plate, s3d.at(vent_tool, on=vent_frames, z=-RIB_DEPTH / 2))
hole_y = -TAB_HEIGHT / 2 + MOUNT_HOLE_OFFSET
s3d.hole(plate, MOUNT_HOLE_DIA, on=[(-tab_x, hole_y), (tab_x, hole_y)])
rib_frames = s3d.grid(3, 1, RIB_SPACING).move(x=-RIB_SPACING / 2, y=0)
rib_tool = s3d.extrude("rib recess tool", s3d.rect(RIB_WIDTH, RIB_HEIGHT), RIB_DEPTH)
s3d.cut(plate, s3d.at(rib_tool, on=rib_frames, z=0))