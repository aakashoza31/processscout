import sand3d as s3d

WIDTH = 50.8
HEIGHT = 50.8
DEPTH = 50.8
HALF_WIDTH = WIDTH / 2
HALF_HEIGHT = HEIGHT / 2
NOTCH_Y = HEIGHT / 2 - 22.39

part = s3d.extrude("ParametricSolid", s3d.poly([
    (-HALF_WIDTH, -HALF_HEIGHT),
    (HALF_WIDTH, -HALF_HEIGHT),
    (HALF_WIDTH, HALF_HEIGHT),
    (0, HALF_HEIGHT),
    (0, NOTCH_Y),
    (-HALF_WIDTH, NOTCH_Y),
]), DEPTH)