import sand3d as s3d

WIDTH = 76.2
DEPTH = 50.8
HEIGHT = 50.8

base = s3d.box("Base", WIDTH, DEPTH, HEIGHT)
profile = s3d.poly([(WIDTH / 3 - WIDTH / 2, 0), (WIDTH / 3 - WIDTH / 2, HEIGHT / 2), (2 * WIDTH / 3 - WIDTH / 2, HEIGHT / 2), (2 * WIDTH / 3 - WIDTH / 2, HEIGHT / 4), (WIDTH / 2, HEIGHT / 4), (WIDTH / 2, 0)])
plane = s3d.Frame((0, 0, 0), normal=(0, -1, 0), up=(0, 0, 1))
cutter = s3d.extrude("Removal", profile, DEPTH + 2 * DEPTH / 1000, both=True, on=plane)
s3d.cut(base, cutter)