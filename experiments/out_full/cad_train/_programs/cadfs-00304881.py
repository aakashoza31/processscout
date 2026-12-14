import sand3d as s3d

HALF_WIDTH = 8.0
BODY_HALF_HEIGHT = 5.0
TAB_INNER_X = 6.0
TAB_OUTER_X = 5.0
TAB_INNER_Y = 3.0
TOP_Y = 6.0
DEPTH = 8.0

part = s3d.extrude("Part", s3d.poly([
    (0, TOP_Y),
    (-TAB_OUTER_X, TOP_Y),
    (-TAB_OUTER_X, TAB_INNER_Y),
    (-TAB_INNER_X, TAB_INNER_Y),
    (-TAB_INNER_X, BODY_HALF_HEIGHT),
    (-HALF_WIDTH, BODY_HALF_HEIGHT),
    (-HALF_WIDTH, -BODY_HALF_HEIGHT),
    (-TAB_INNER_X, -BODY_HALF_HEIGHT),
    (-TAB_INNER_X, -TAB_INNER_Y),
    (-TAB_OUTER_X, -TAB_INNER_Y),
    (-TAB_OUTER_X, -TOP_Y),
    (0, -TOP_Y),
    (TAB_OUTER_X, -TOP_Y),
    (TAB_OUTER_X, -TAB_INNER_Y),
    (TAB_INNER_X, -TAB_INNER_Y),
    (TAB_INNER_X, -BODY_HALF_HEIGHT),
    (HALF_WIDTH, -BODY_HALF_HEIGHT),
    (HALF_WIDTH, BODY_HALF_HEIGHT),
    (TAB_INNER_X, BODY_HALF_HEIGHT),
    (TAB_INNER_X, TAB_INNER_Y),
    (TAB_OUTER_X, TAB_INNER_Y),
    (TAB_OUTER_X, TOP_Y),
]), DEPTH)
s3d.chamfer(part, 1.0, edges="top")
s3d.chamfer(part, 1.0, edges="bottom")
