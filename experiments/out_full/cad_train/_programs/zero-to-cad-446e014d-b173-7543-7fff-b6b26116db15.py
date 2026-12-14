import sand3d as s3d
OUTER_FLAT = 80.0
THICKNESS = 10.0
BOSS_DIA = 30.0
BOSS_H = 5.0
GROOVE_WIDTH = 5.0
GROOVE_DEPTH = 3.0
HOLE_DIA = 5.0
HOLE_RADIUS = 35.0
HOLE_COUNT = 5
CHAMFER = 0.5
TAB_LEN = 12.0
TAB_WID = 6.0
TAB_THK = 2.0
TAB_OVERLAP = 0.2
INSET = TAB_WID / 2 + 1.0
TAB_HEIGHT = TAB_THK + TAB_OVERLAP
TAB_BOTTOM = THICKNESS - TAB_HEIGHT
INNER_FLAT = OUTER_FLAT - 2 * GROOVE_WIDTH

result = s3d.extrude("base", s3d.polygon(6, OUTER_FLAT), THICKNESS)
result = s3d.at(result, rz=30)
s3d.hole(result, HOLE_DIA, on=s3d.ring(HOLE_COUNT, HOLE_RADIUS))
tab_a = s3d.at(s3d.box("tab_a", TAB_LEN, TAB_WID, TAB_HEIGHT), x=31.1769, y=18.0, z=TAB_BOTTOM)
tab_b = s3d.at(s3d.box("tab_b", TAB_LEN, TAB_WID, TAB_HEIGHT), x=0, y=36.0, z=TAB_BOTTOM)
s3d.join(result, tab_a, tab_b)