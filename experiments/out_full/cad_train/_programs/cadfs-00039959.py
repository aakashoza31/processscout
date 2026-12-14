import sand3d as s3d

BODY_WIDTH = 38.1
BODY_LENGTH = 76.2
BASE_THICKNESS = 1.27
WEB_LENGTH = 101.6
TOP_THICKNESS = 1.27
BODY_HEIGHT = BASE_THICKNESS + WEB_LENGTH + TOP_THICKNESS
HOLE_DEPTH = 25.4

body = s3d.box("Perforated body", BODY_WIDTH, BODY_LENGTH, BODY_HEIGHT)
s3d.hole(body, 7.5, depth=HOLE_DEPTH, on=[s3d.Frame((-8.89, 30.48, BODY_HEIGHT)), s3d.Frame((8.89, 30.48, BODY_HEIGHT))])
s3d.hole(body, 8.5, depth=HOLE_DEPTH, on=[s3d.Frame((-8.89, 17.78, BODY_HEIGHT)), s3d.Frame((8.89, 17.78, BODY_HEIGHT))])
s3d.hole(body, 10.0, depth=HOLE_DEPTH, on=[s3d.Frame((-8.89, 3.81, BODY_HEIGHT)), s3d.Frame((8.89, 3.81, BODY_HEIGHT))])
s3d.hole(body, 11.5, depth=HOLE_DEPTH, on=[s3d.Frame((-8.89, -11.43, BODY_HEIGHT)), s3d.Frame((8.89, -11.43, BODY_HEIGHT))])
s3d.hole(body, 12.5, depth=HOLE_DEPTH, on=[s3d.Frame((-8.89, -27.94, BODY_HEIGHT)), s3d.Frame((8.89, -27.94, BODY_HEIGHT))])