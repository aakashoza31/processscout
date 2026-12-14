import sand3d as s3d

LENGTH = 38.1
HEIGHT = 25.4
SHOULDER_HEIGHT = 12.7
TOP_LENGTH = 12.7
DEPTH = 25.4

solid = s3d.extrude("ParametricSolid", s3d.poly([
    (-LENGTH / 2, HEIGHT / 2 - HEIGHT),
    (LENGTH / 2, HEIGHT / 2 - HEIGHT),
    (LENGTH / 2, HEIGHT / 2 - SHOULDER_HEIGHT),
    (LENGTH / 6, HEIGHT / 2),
    (-LENGTH / 6, HEIGHT / 2),
    (-LENGTH / 2, HEIGHT / 2 - SHOULDER_HEIGHT),
]), DEPTH)