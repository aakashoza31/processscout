import sand3d as s3d

BLOCK_LENGTH = 60.0
BLOCK_WIDTH = 30.0
BLOCK_HEIGHT = 12.0
SEAT_DIAMETER = 20.0
SEAT_DEPTH = 8.0
TAB_LENGTH = 25.0
TAB_WIDTH = 8.0
TAB_THICKNESS = BLOCK_HEIGHT
TAB_OVERLAP = 2.0
TAB_HOLE_DIAMETER = 4.0
TAB_HOLE_SPACING = 12.0
CHAMFER_SIZE = 1.0

base = s3d.box("Assembly", BLOCK_LENGTH, BLOCK_WIDTH, BLOCK_HEIGHT)
tabs = s3d.at(s3d.box("Tab", TAB_WIDTH, TAB_LENGTH, TAB_THICKNESS), y=BLOCK_WIDTH / 2 + TAB_LENGTH / 2 - TAB_OVERLAP)
other_tab = s3d.transform(s3d.copy(tabs), mirror="y")
s3d.join(base, tabs, other_tab)
s3d.pocket(base, s3d.circle(SEAT_DIAMETER), depth=SEAT_DEPTH, on=base.face("top"))
end_y = BLOCK_WIDTH / 2 + TAB_LENGTH - TAB_OVERLAP
hole_frames = s3d.grid(2, 1, TAB_HOLE_SPACING).move(y=end_y, z=BLOCK_HEIGHT / 2).turn(rx=-90)
hole_frames_other = s3d.grid(2, 1, TAB_HOLE_SPACING).move(y=-end_y, z=BLOCK_HEIGHT / 2).turn(rx=90)
s3d.hole(base, TAB_HOLE_DIAMETER, depth=BLOCK_HEIGHT + TAB_THICKNESS + SEAT_DEPTH, on=hole_frames)
s3d.hole(base, TAB_HOLE_DIAMETER, depth=BLOCK_HEIGHT + TAB_THICKNESS + SEAT_DEPTH, on=hole_frames_other)
s3d.chamfer(base, CHAMFER_SIZE, edges="top")