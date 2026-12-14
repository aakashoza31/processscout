import sand3d as s3d

WIDTH = 38.1
DEPTH = 25.4
HEIGHT = 25.4
SHOULDER_X = 19.05
SHOULDER_HEIGHT = 19.05
SLOPE_END_X = 31.75
LOWER_HEIGHT = 6.35

solid = s3d.extrude("ParametricSolid", s3d.poly([
    (-WIDTH / 2, 0),
    (WIDTH / 2, 0),
    (WIDTH / 2, SHOULDER_HEIGHT),
    (SLOPE_END_X - WIDTH / 2, HEIGHT),
    (SHOULDER_X - WIDTH / 2, HEIGHT),
    (-WIDTH / 2, LOWER_HEIGHT),
]), DEPTH)
s3d.transform(solid, rx=90, y=DEPTH / 2)