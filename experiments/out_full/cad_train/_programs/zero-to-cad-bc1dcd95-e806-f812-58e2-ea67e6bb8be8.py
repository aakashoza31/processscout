import sand3d as s3d
FRAME_WIDTH = 80.0
FRAME_HEIGHT = 50.0
FRAME_THICKNESS = 6.0
WALL_THICKNESS = 5.0
TAB_WIDTH = 20.0
TAB_LENGTH = 30.0
TAB_OVERLAP = 0.01
X_SHIFT = 3.0
Z_SHIFT = 15.0
inner_width = FRAME_WIDTH - 2 * WALL_THICKNESS
inner_height = FRAME_HEIGHT - 2 * WALL_THICKNESS
frame = s3d.at(s3d.box("frame", FRAME_WIDTH, FRAME_HEIGHT, FRAME_THICKNESS), x=-X_SHIFT, z=Z_SHIFT)
opening = s3d.at(s3d.box("opening tool", inner_width, inner_height, FRAME_THICKNESS + 2), x=-X_SHIFT, z=Z_SHIFT - 1)
s3d.cut(frame, opening)
tab = s3d.at(s3d.box("tab", FRAME_THICKNESS + TAB_OVERLAP, TAB_WIDTH, TAB_LENGTH), x=FRAME_WIDTH / 2 + (FRAME_THICKNESS - TAB_OVERLAP) / 2 - X_SHIFT, z=0)
s3d.join(frame, tab)