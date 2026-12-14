import sand3d as s3d

WIDTH = 38.1
HEIGHT = 35.09
DEPTH = 25.4
LEDGE_HEIGHT = 12.7
BEVEL_TOP_X = 12.7
BEVEL_BOTTOM_X = 28.0

part = s3d.extrude("Part", s3d.poly([(0, 0), (WIDTH, 0), (WIDTH, LEDGE_HEIGHT), (BEVEL_BOTTOM_X, LEDGE_HEIGHT), (BEVEL_TOP_X, HEIGHT), (0, HEIGHT)]), DEPTH, on=s3d.Frame((-WIDTH / 2, -DEPTH / 2, 0), normal=(0, -1, 0), up=(0, 0, 1)))