import sand3d as s3d

WIDTH = 130.0
DEPTH = 78.0
HEIGHT = 150.0
TOP_THICKNESS = 9.0
SIDE_THICKNESS = 9.0
BACK_THICKNESS = 10.5
OPENING_WIDTH = 112.0
CHAMFER_WIDTH = 5.0
LARGE_HOLE_RADIUS = 7.0
SMALL_HOLE_RADIUS = 3.0
REAR_HOLE_RADIUS = 2.5
TAB_WIDTH = 32.0
TAB_DEPTH = 13.0
TAB_HEIGHT = 44.0
LOWER_BLOCK_WIDTH = 16.0
LOWER_BLOCK_DEPTH = 13.0
LOWER_BLOCK_HEIGHT = 22.0

cabinet = s3d.box("cabinet", WIDTH, DEPTH, HEIGHT)
opening = s3d.box("opening", OPENING_WIDTH, DEPTH - BACK_THICKNESS, HEIGHT - TOP_THICKNESS)
opening = s3d.at(opening, y=-(BACK_THICKNESS / 2), z=0)
cabinet = s3d.cut(cabinet, opening)
s3d.chamfer(cabinet, CHAMFER_WIDTH, edges="top", angle=25)
s3d.hole(cabinet, 2 * LARGE_HOLE_RADIUS, depth=TOP_THICKNESS + 4, on=[(5.5, 6.5, HEIGHT - TOP_THICKNESS / 2)])
s3d.hole(cabinet, 2 * SMALL_HOLE_RADIUS, depth=TOP_THICKNESS + 4, on=[(-29.3, -28.3, HEIGHT - TOP_THICKNESS / 2), (-29.3, 41.3, HEIGHT - TOP_THICKNESS / 2), (40.3, 41.3, HEIGHT - TOP_THICKNESS / 2), (40.3, -28.3, HEIGHT - TOP_THICKNESS / 2)])
rear_frames = [s3d.Frame((x, DEPTH / 2 - BACK_THICKNESS / 2, z), normal=(0, 1, 0), up=(0, 0, 1)) for x in (-28.5, 17.5) for z in (94.0, 107.0)]
s3d.hole(cabinet, 2 * REAR_HOLE_RADIUS, depth=BACK_THICKNESS + 4, on=rear_frames)
tab = s3d.box("internal_tab", TAB_WIDTH, TAB_DEPTH, TAB_HEIGHT)
tab = s3d.at(tab, y=-DEPTH / 2 + TAB_DEPTH / 2, z=HEIGHT - TOP_THICKNESS - TAB_HEIGHT)
lower = s3d.box("lower_block", LOWER_BLOCK_WIDTH, LOWER_BLOCK_DEPTH, LOWER_BLOCK_HEIGHT)
lower = s3d.at(lower, x=-8, y=-DEPTH / 2 + LOWER_BLOCK_DEPTH / 2, z=HEIGHT - TOP_THICKNESS - TAB_HEIGHT - LOWER_BLOCK_HEIGHT)
cabinet = s3d.join(cabinet, tab, lower)
tab_frame = s3d.Frame((0, -DEPTH / 2 + TAB_DEPTH / 2, HEIGHT - 28), normal=(0, -1, 0), up=(0, 0, 1))
s3d.hole(cabinet, 6, depth=TAB_DEPTH + 4, on=[tab_frame])