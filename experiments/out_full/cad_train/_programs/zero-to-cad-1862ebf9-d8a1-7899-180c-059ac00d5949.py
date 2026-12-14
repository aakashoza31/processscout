import sand3d as s3d

WIDTH = 80.0
DEPTH = 50.0
HEIGHT = 15.0
WALL_THK = 1.5
TAB_WIDTH = 20.0
TAB_HEIGHT = 5.0
TAB_THK = WALL_THK + 0.5
CHAMFER_DIST = 0.3
HOLE_DIA = 2.0
HOLE_PATTERN_ROWS = 2
HOLE_PATTERN_COLS = 3
HOLE_SPACING_X = 20.0
HOLE_SPACING_Y = 15.0

outer = s3d.extrude("Enclosure", s3d.rect(WIDTH, DEPTH, chamfer=CHAMFER_DIST), HEIGHT)
inner = s3d.extrude("Interior opening", s3d.rect(WIDTH - 2 * WALL_THK, DEPTH - 2 * WALL_THK, chamfer=CHAMFER_DIST), HEIGHT + 2 * WALL_THK, on=s3d.Frame((0, 0, -WALL_THK)))
s3d.cut(outer, inner)

tab = s3d.box("Tab", TAB_WIDTH, TAB_HEIGHT, TAB_THK)
tab = s3d.at(tab, y=DEPTH / 2 + TAB_HEIGHT / 2, z=HEIGHT / 2 - TAB_THK / 2)
s3d.join(outer, tab)

pocket_width = TAB_WIDTH - 4
pocket_thk = TAB_THK - 0.2
pocket_depth = 0.4
pocket = s3d.box("Tab recess cutter", pocket_width, pocket_depth, pocket_thk)
pocket = s3d.at(pocket, y=DEPTH / 2 + TAB_HEIGHT - pocket_depth / 2, z=HEIGHT / 2 - pocket_thk / 2)
s3d.cut(outer, pocket)