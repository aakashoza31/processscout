import sand3d as s3d

WIDTH = 38.1
DEPTH = 25.4
HEIGHT = 31.75
LEDGE_HEIGHT = 12.7

solid = s3d.extrude("ParametricSolid", s3d.poly([(0, 0), (DEPTH, 0), (DEPTH, HEIGHT), (DEPTH / 2, LEDGE_HEIGHT), (0, LEDGE_HEIGHT)]), WIDTH, on=s3d.Frame((-WIDTH / 2, -DEPTH / 2, 0), normal=(1, 0, 0), up=(0, 0, 1)))