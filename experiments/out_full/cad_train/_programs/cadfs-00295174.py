import sand3d as s3d

OUTER_BACK = 385.0
INNER_BACK = 375.0
FRONT_WIDTH = 310.0
DEPTH_TO_FRONT = 20.0
FRONT_DEPTH = 16.0
WALL = 1.0
HOLE_RADIUS = 4.5
HOLE_OFFSET = 25.0
HOLE_SPACING = 62.5
HOLE_CUT_DEPTH = 50.0

outer = s3d.loft("outer shell",
    s3d.at(s3d.rect(OUTER_BACK, OUTER_BACK), z=0),
    s3d.at(s3d.rect(FRONT_WIDTH, FRONT_WIDTH), z=DEPTH_TO_FRONT),
    s3d.at(s3d.rect(FRONT_WIDTH, FRONT_WIDTH), z=DEPTH_TO_FRONT + FRONT_DEPTH))
void = s3d.loft("inner void",
    s3d.at(s3d.rect(INNER_BACK, INNER_BACK), z=0),
    s3d.at(s3d.rect(FRONT_WIDTH - 2*WALL, FRONT_WIDTH - 2*WALL), z=DEPTH_TO_FRONT),
    s3d.at(s3d.rect(FRONT_WIDTH - 2*WALL, FRONT_WIDTH - 2*WALL), z=DEPTH_TO_FRONT + FRONT_DEPTH))
s3d.cut(outer, void)
# The specified rail points lie inside the open centre, so the source's cuts do not intersect the frame.