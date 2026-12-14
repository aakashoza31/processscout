import sand3d as s3d

WIDTH = 76.2
HEIGHT = 38.1
DEPTH = 457.2
GROOVE_RADIUS = 6.35

part = s3d.box("Part", WIDTH, HEIGHT, DEPTH)
cutter = s3d.cylinder("Groove cutter", GROOVE_RADIUS * 2, DEPTH + 2)
cutters = s3d.at(cutter, on=[s3d.Frame((0, HEIGHT / 2, -1)), s3d.Frame((0, -HEIGHT / 2, -1)), s3d.Frame((WIDTH / 2, 0, -1)), s3d.Frame((-WIDTH / 2, 0, -1))])
s3d.cut(part, cutters)