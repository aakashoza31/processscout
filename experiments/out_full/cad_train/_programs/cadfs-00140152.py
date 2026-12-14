import sand3d as s3d
OUTER_HALF_WIDTH = 749.3
BOTTOM = 12.7
TOP = 749.3
DEPTH = 12.7
FRAME = 12.7
OUTER_WIDTH = 2 * OUTER_HALF_WIDTH
OUTER_HEIGHT = TOP - BOTTOM
Y_CENTRE = (BOTTOM + TOP) / 2

def upright(x):
    ob = s3d.box("upright", FRAME, OUTER_HEIGHT - 2 * FRAME, DEPTH)
    return s3d.at(ob, x=x, y=Y_CENTRE - Y_CENTRE, z=0)

frame = s3d.box("bottom_rail", OUTER_WIDTH, FRAME, DEPTH)
frame = s3d.at(frame, y=BOTTOM + FRAME / 2 - Y_CENTRE, z=0)
top_rail = s3d.box("top_rail", OUTER_WIDTH, FRAME, DEPTH)
top_rail = s3d.at(top_rail, y=TOP - FRAME / 2 - Y_CENTRE, z=0)
left_rail = s3d.box("left_rail", FRAME, OUTER_HEIGHT - 2 * FRAME, DEPTH)
left_rail = s3d.at(left_rail, x=-OUTER_HALF_WIDTH + FRAME / 2, y=0, z=0)
right_rail = s3d.box("right_rail", FRAME, OUTER_HEIGHT - 2 * FRAME, DEPTH)
right_rail = s3d.at(right_rail, x=OUTER_HALF_WIDTH - FRAME / 2, y=0, z=0)
uprights = [upright(x) for x in (-615.95, -571.5, -241.3, -177.8, 177.8, 241.3, 571.5, 615.95)]
lower_rail = s3d.box("lower_inner_rail", 1231.9, FRAME, DEPTH)
lower_rail = s3d.at(lower_rail, y=146.05 - Y_CENTRE, z=0)
s3d.join(frame, top_rail, left_rail, right_rail, uprights, lower_rail)