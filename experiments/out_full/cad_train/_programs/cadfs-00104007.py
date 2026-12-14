import sand3d as s3d
OUTER_WIDTH = 60.0
OUTER_DEPTH = 70.0
HEIGHT = 60.0
WALL_THICKNESS = 5.0
CORNER_RADIUS = 2.0
HOLE_RADIUS = 3.5
HOLE_HEIGHT = 10.0
body = s3d.extrude("HollowBody", s3d.rect(OUTER_WIDTH, OUTER_DEPTH, r=CORNER_RADIUS), HEIGHT)
s3d.pocket(body, s3d.rect(OUTER_WIDTH - 2 * WALL_THICKNESS, OUTER_DEPTH - 2 * WALL_THICKNESS, r=CORNER_RADIUS), depth=HEIGHT)
s3d.hole(body, 2 * HOLE_RADIUS, depth=None, on=s3d.Frame((0, OUTER_DEPTH / 2, HOLE_HEIGHT), normal=(0, -1, 0)))