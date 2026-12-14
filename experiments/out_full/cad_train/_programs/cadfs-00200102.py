import sand3d as s3d

LARGE_WIDTH = 39.95
SMALL_WIDTH = 2.0
LARGE_HEIGHT = 27.51
SMALL_HEIGHT = 16.07
DEPTH = 25.0
WALL = 2.5
LARGE_CHAMFER = 5.0
EDGE_CHAMFER = 1.0

outer_profile = [(-LARGE_WIDTH, 0), (SMALL_WIDTH, 0), (SMALL_WIDTH, SMALL_HEIGHT), (0, SMALL_HEIGHT), (0, LARGE_HEIGHT), (-LARGE_WIDTH, LARGE_HEIGHT)]
body = s3d.extrude("OuterBody", s3d.poly(outer_profile), DEPTH)
inner_profile = [(-LARGE_WIDTH + WALL, -WALL), (SMALL_WIDTH - WALL, -WALL), (SMALL_WIDTH - WALL, SMALL_HEIGHT - WALL), (-WALL, SMALL_HEIGHT - WALL), (-WALL, LARGE_HEIGHT - WALL), (-LARGE_WIDTH + WALL, LARGE_HEIGHT - WALL)]
cavity = s3d.at(s3d.extrude("Cavity", s3d.poly(inner_profile), DEPTH - 2 * WALL), z=WALL)
s3d.cut(body, cavity)
s3d.chamfer(body, EDGE_CHAMFER, edges="all", angle=25)
s3d.transform(body, x=(LARGE_WIDTH - SMALL_WIDTH) / 2, y=0, z=0)