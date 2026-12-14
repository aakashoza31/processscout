import sand3d as s3d
OUTER_HALF_WIDTH = 12.7
INNER_HALF_WIDTH = 11.1125
LENGTH = 457.2
WALL_THICKNESS = OUTER_HALF_WIDTH - INNER_HALF_WIDTH
SMALL_HOLE_RADIUS = 2.15
LARGE_HOLE_RADIUS = 4.7625
HOLE_DEPTH = WALL_THICKNESS + 2.0
body = s3d.box("SquareTube", 2 * OUTER_HALF_WIDTH, 2 * OUTER_HALF_WIDTH, LENGTH)
void = s3d.at(s3d.box("InnerVoid", 2 * INNER_HALF_WIDTH, 2 * INNER_HALF_WIDTH, LENGTH), z=0)
s3d.cut(body, void)
left_small = [s3d.Frame((-OUTER_HALF_WIDTH, 0, 12.7), normal=(-1, 0, 0), up=(0, 0, 1)), s3d.Frame((-OUTER_HALF_WIDTH, 0, 88.9), normal=(-1, 0, 0), up=(0, 0, 1)), s3d.Frame((-OUTER_HALF_WIDTH, 0, 368.3), normal=(-1, 0, 0), up=(0, 0, 1)), s3d.Frame((-OUTER_HALF_WIDTH, 0, 444.5), normal=(-1, 0, 0), up=(0, 0, 1))]
right_large = [s3d.Frame((OUTER_HALF_WIDTH, 0, 12.7), normal=(1, 0, 0), up=(0, 0, 1)), s3d.Frame((OUTER_HALF_WIDTH, 0, 88.9), normal=(1, 0, 0), up=(0, 0, 1)), s3d.Frame((OUTER_HALF_WIDTH, 0, 368.3), normal=(1, 0, 0), up=(0, 0, 1)), s3d.Frame((OUTER_HALF_WIDTH, 0, 444.5), normal=(1, 0, 0), up=(0, 0, 1))]
left_large = [s3d.Frame((-OUTER_HALF_WIDTH, 0, 114.3), normal=(-1, 0, 0), up=(0, 0, 1)), s3d.Frame((-OUTER_HALF_WIDTH, 0, 342.9), normal=(-1, 0, 0), up=(0, 0, 1))]
s3d.hole(body, 2 * SMALL_HOLE_RADIUS, on=left_small, depth=HOLE_DEPTH)
s3d.hole(body, 2 * LARGE_HOLE_RADIUS, on=right_large, depth=HOLE_DEPTH)
s3d.hole(body, 2 * LARGE_HOLE_RADIUS, on=left_large, depth=HOLE_DEPTH)