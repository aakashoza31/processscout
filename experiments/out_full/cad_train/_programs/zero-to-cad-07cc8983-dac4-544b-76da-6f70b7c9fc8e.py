import sand3d as s3d

OUTER_DIA = 80.0
CAP_HEIGHT = 30.0
WALL_THICKNESS = 5.0
TOP_THICKNESS = 5.0
INNER_DIA = OUTER_DIA - 2 * WALL_THICKNESS
RIDGE_HEIGHT = 4.0
RIDGE_RADIAL_THICKNESS = 2.0
RIDGE_RADIUS = INNER_DIA / 2 - RIDGE_RADIAL_THICKNESS
RELIEF_WIDTH = 12.0
RELIEF_HEIGHT = 4.0
RELIEF_DEPTH = 3.0
CHAMFER_SIZE = 2.0
HOLE_DIA = 8.0
HOLE_SPACING = 40.0
BOSS_DIA = 15.0
BOSS_HEIGHT = 5.0

cap = s3d.extrude("cap", s3d.circle(OUTER_DIA), CAP_HEIGHT)
cavity = s3d.at(s3d.cylinder("cavity", INNER_DIA, CAP_HEIGHT - TOP_THICKNESS), z=0)
s3d.cut(cap, cavity)
ridge = s3d.at(s3d.cylinder("internal ridge", 2 * RIDGE_RADIUS, RIDGE_HEIGHT), z=CAP_HEIGHT - TOP_THICKNESS - RIDGE_HEIGHT)
s3d.join(cap, ridge)
relief = s3d.at(s3d.box("side relief", RELIEF_DEPTH, RELIEF_WIDTH, RELIEF_HEIGHT), x=OUTER_DIA / 2 - RELIEF_DEPTH / 2, y=0, z=CAP_HEIGHT / 2 - RELIEF_HEIGHT / 2)
s3d.cut(cap, relief)
boss = s3d.at(s3d.cylinder("alignment boss", BOSS_DIA, BOSS_HEIGHT), z=CAP_HEIGHT - TOP_THICKNESS)
s3d.join(cap, boss)
s3d.hole(cap, HOLE_DIA, on=s3d.grid(2, 1, HOLE_SPACING))