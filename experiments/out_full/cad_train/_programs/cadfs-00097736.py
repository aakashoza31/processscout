import sand3d as s3d
WIDTH = 50.0
HEIGHT = 25.0
DEPTH = 50.0
LARGE_RADIUS = 20.0
LARGE_CUT_DEPTH = 15.0
TOP_RADIUS = 12.0
SMALL_RADIUS = 2.5
SMALL_CUT_DEPTH = 25.0
EPSILON = 0.01
part = s3d.box("Part", WIDTH, HEIGHT, DEPTH)
large_tool = s3d.at(s3d.cylinder("large cutter", LARGE_RADIUS * 2, LARGE_CUT_DEPTH), y=-HEIGHT / 2, z=(DEPTH - LARGE_CUT_DEPTH) / 2)
s3d.cut(part, large_tool)
top_tool = s3d.at(s3d.cylinder("top cutter", TOP_RADIUS * 2, DEPTH + 2 * EPSILON), y=-HEIGHT / 2)
s3d.cut(part, top_tool)
small_tool = s3d.at(s3d.cylinder("small cutter", SMALL_RADIUS * 2, SMALL_CUT_DEPTH + EPSILON), ry=90, x=WIDTH / 2 - (SMALL_CUT_DEPTH + EPSILON) / 2, y=-HEIGHT / 2, z=DEPTH / 2)
s3d.cut(part, small_tool)