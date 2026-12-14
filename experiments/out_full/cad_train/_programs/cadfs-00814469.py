import sand3d as s3d

WIDTH = 10
TOP = 5
BOTTOM = -5
NOTCH_X = 5
DEPTH = 10

part = s3d.extrude("Part", s3d.poly([(0, 0), (WIDTH, 0), (WIDTH, TOP), (0, TOP), (WIDTH, BOTTOM), (NOTCH_X, BOTTOM)]), DEPTH, both=True)
s3d.at(part, x=-WIDTH / 2, z=DEPTH / 2, rx=90)