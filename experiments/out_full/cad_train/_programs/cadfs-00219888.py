import sand3d as s3d

BASE_LENGTH = 177.8
BASE_HEIGHT = 165.1
BASE_DEPTH = 25.4
UPPER_HEIGHT = 140.42
UPPER_RIGHT_X = 20.45
UPPER_TOP_LEFT_X = 177.8
UPPER_TOP_RIGHT_X = 101.62
UPPER_DEPTH = 152.4
HOLE_CENTER_X = 101.6
HOLE_CENTER_Y = 70.88
HOLE_RADIUS = 17.98

base = s3d.extrude("Base", s3d.poly([(0, 0), (-BASE_LENGTH, 0), (-BASE_LENGTH, BASE_HEIGHT), (-BASE_LENGTH / 2, BASE_HEIGHT)]), BASE_DEPTH)
upper = s3d.extrude("Upper", s3d.poly([(-BASE_LENGTH, 0), (-BASE_LENGTH, UPPER_HEIGHT), (-UPPER_TOP_RIGHT_X, UPPER_HEIGHT), (-UPPER_RIGHT_X, 0)]), UPPER_DEPTH, on=s3d.Frame((0, 0, BASE_DEPTH)))
body = s3d.join(base, upper)
face_x = -BASE_LENGTH * (HOLE_CENTER_Y / BASE_HEIGHT)
nx = BASE_HEIGHT / (BASE_LENGTH**2 + BASE_HEIGHT**2)**0.5
ny = BASE_LENGTH / (BASE_LENGTH**2 + BASE_HEIGHT**2)**0.5
hole_frame = s3d.Frame((face_x, HOLE_CENTER_Y, HOLE_CENTER_X), (nx, ny, 0))
s3d.hole(body, 2 * HOLE_RADIUS, on=hole_frame)
body = s3d.transform(body, x=BASE_LENGTH / 2, y=-BASE_HEIGHT / 2, z=0)
