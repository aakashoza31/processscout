import sand3d as s3d

WIDTH = 476.0
HEIGHT = 210.0
BASE_THICKNESS = 10.0
RIDGE_HEIGHT = 30.0

profile = s3d.poly([(-HEIGHT / 2, 0), (HEIGHT / 2, 0), (HEIGHT / 2, BASE_THICKNESS), (0, BASE_THICKNESS + RIDGE_HEIGHT), (-HEIGHT / 2, BASE_THICKNESS)])
part = s3d.extrude("ParametricSolid", profile, WIDTH, both=True)
part = s3d.transform(part, rx=90, rz=90)
