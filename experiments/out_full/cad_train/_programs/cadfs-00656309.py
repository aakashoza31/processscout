import sand3d as s3d

BASE_HALF = 250.0
BASE_SIZE = 2.0 * BASE_HALF
BASE_DEPTH = 75.0
EDGE_OFFSET = 5.0
GROOVE_WIDTH = 5.5
GROOVE_DEPTH = 15.0

INNER_EDGE = BASE_HALF - EDGE_OFFSET - GROOVE_WIDTH
GROOVE_CENTER = BASE_HALF - EDGE_OFFSET - GROOVE_WIDTH / 2.0

body = s3d.box("ParametricSolid", BASE_SIZE, BASE_SIZE, BASE_DEPTH)
left_groove = s3d.box("left groove tool", GROOVE_WIDTH, 2.0 * INNER_EDGE, GROOVE_DEPTH)
left_groove = s3d.at(left_groove, x=-GROOVE_CENTER, z=BASE_DEPTH - GROOVE_DEPTH)
right_groove = s3d.copy(left_groove)
right_groove = s3d.at(right_groove, x=GROOVE_CENTER)
back_groove = s3d.box("back groove tool", 2.0 * INNER_EDGE, GROOVE_WIDTH, GROOVE_DEPTH)
back_groove = s3d.at(back_groove, y=GROOVE_CENTER, z=BASE_DEPTH - GROOVE_DEPTH)
s3d.cut(body, left_groove, right_groove, back_groove)