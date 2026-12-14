import sand3d as s3d

DEPTH = 1397
OUTER_WIDTH = 76.2
OUTER_HEIGHT = 139.7
WALL = 1.31
TIP_X = 8.98
TIP_Y = 130.72
INNER_TIP_X = 8.05
INNER_TIP_Y = 129.79
INNER_TOP_Y = 136.54

profile = s3d.poly([
    (-TIP_X, TIP_Y),
    (0, OUTER_HEIGHT),
    (0, 0),
    (-OUTER_WIDTH, 0),
    (-OUTER_WIDTH, WALL),
    (-WALL, WALL),
    (-WALL, INNER_TOP_Y),
    (-INNER_TIP_X, INNER_TIP_Y),
])
body = s3d.extrude("ParametricSolid", profile, DEPTH)
s3d.at(body, x=OUTER_WIDTH / 2, y=-OUTER_HEIGHT / 2)