import sand3d as s3d
BODY_WIDTH = 7000
BODY_DEPTH = 5000
BODY_HEIGHT = 4100
WALL_THICKNESS = 100
TOP_CUT_DEPTH = 150
FRONT_CUT_DEPTH = 150
SIDE_CUT_DEPTH = 150
body = s3d.box("body", BODY_WIDTH, BODY_DEPTH, BODY_HEIGHT)
inner = s3d.at(s3d.box("interior", BODY_WIDTH - 2 * WALL_THICKNESS, BODY_DEPTH - 2 * WALL_THICKNESS, BODY_HEIGHT - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(body, inner)
# openings in top, coordinates translated by the original bounding-box centre
forbidden = None
