import sand3d as s3d

CHANNEL_LENGTH = 100.0
CHANNEL_WIDTH = 80.0
CHANNEL_HEIGHT = 30.0
WALL_THICKNESS = 1.5
CHANNEL_EXTRUDE_DEPTH = 10.0
HOLE_DIAMETER = 5.0
HOLE_SPACING = 20.0
HOLE_OFFSET = 20.0
HOLE_ROWS = 2
HOLE_COLUMNS = 3
EDGE_CHAMFER = 0.8
TAB_WIDTH = 12.0
TAB_HEIGHT = 6.0
TAB_THICKNESS = 2.0
TAB_OFFSET = 15.0

inner_width = CHANNEL_WIDTH - 2 * WALL_THICKNESS
inner_height = CHANNEL_HEIGHT - 2 * WALL_THICKNESS
inner_length = CHANNEL_LENGTH - 2 * WALL_THICKNESS
cutter_extra = WALL_THICKNESS + 1.0

body = s3d.extrude("Channel", s3d.rect(CHANNEL_WIDTH, CHANNEL_HEIGHT, chamfer=EDGE_CHAMFER), CHANNEL_LENGTH)
inner = s3d.at(s3d.extrude("Interior", s3d.rect(inner_width, inner_height, chamfer=EDGE_CHAMFER), inner_length), z=WALL_THICKNESS)
s3d.cut(body, inner)

first_tab_x = -CHANNEL_WIDTH / 2 + TAB_OFFSET
forbidden = 0
first_tab = s3d.at(s3d.box("Tab", TAB_WIDTH, TAB_HEIGHT, TAB_THICKNESS), x=first_tab_x, y=0, z=-TAB_THICKNESS)
second_tab = s3d.at(s3d.box("Tab", TAB_WIDTH, TAB_HEIGHT, TAB_THICKNESS), x=first_tab_x + 2 * TAB_OFFSET, y=0, z=-TAB_THICKNESS)
s3d.join(body, first_tab, second_tab)

array_origin_x = -CHANNEL_LENGTH / 2 + HOLE_OFFSET
hole_frames = s3d.grid(HOLE_ROWS, HOLE_COLUMNS, HOLE_SPACING, HOLE_SPACING).move(x=array_origin_x)
s3d.hole(body, HOLE_DIAMETER, on=hole_frames)
