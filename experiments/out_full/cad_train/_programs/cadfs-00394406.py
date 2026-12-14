import sand3d as s3d

LENGTH = 140.03
HEIGHT = 102.64
RIGHT_VERTICAL_HEIGHT = 77.24
TOP_LENGTH = 114.63
CORNER_RADIUS = LENGTH - TOP_LENGTH
CHAMFER_WIDTH = 38.1
DEPTH = 151.892

solid = s3d.extrude("ParametricSolid", s3d.poly([
    (-LENGTH / 2, 0),
    (LENGTH / 2, 0),
    (LENGTH / 2, RIGHT_VERTICAL_HEIGHT),
    s3d.arc(center=(TOP_LENGTH - LENGTH / 2, RIGHT_VERTICAL_HEIGHT), r=CORNER_RADIUS, start=0, end=90),
    (CHAMFER_WIDTH - LENGTH / 2, HEIGHT),
    (-LENGTH / 2, HEIGHT - CHAMFER_WIDTH),
]), DEPTH, both=True)
solid = s3d.transform(solid, rx=90)