import sand3d as s3d

BASE_HALF_X = 1474.75
BASE_HALF_Y = 1024.22
BASE_BOTTOM = 25.4
BASE_DEPTH = 254.0
PLATE_HALF_X = 927.1
PLATE_BOTTOM_Y = -584.2
PLATE_TOP_Y = 533.4
PLATE_HEIGHT = 50.8
RIDGE_HALF_X = 800.1
RIDGE_BOTTOM_Y = 254.0
RIDGE_TOP_Y = 304.8
RIDGE_HEIGHT = 25.4

base = s3d.at(s3d.box("Base", 2 * BASE_HALF_X, 2 * BASE_HALF_Y, BASE_DEPTH), z=BASE_BOTTOM)
plate = s3d.extrude("RaisedPlate", s3d.poly([
    (-800.1, -457.2),
    (-927.1, -584.2),
    (927.1, -584.2),
    (800.1, -457.2),
    (800.1, 457.2),
    (927.1, 533.4),
    (-927.1, 533.4),
    (-800.1, 457.2),
]), PLATE_HEIGHT)
plate = s3d.at(plate, z=BASE_BOTTOM + BASE_DEPTH)
ridge = s3d.at(s3d.box("UpperRidge", 2 * RIDGE_HALF_X, RIDGE_TOP_Y - RIDGE_BOTTOM_Y, RIDGE_HEIGHT), y=(RIDGE_BOTTOM_Y + RIDGE_TOP_Y) / 2, z=BASE_BOTTOM + BASE_DEPTH + PLATE_HEIGHT)
s3d.join(base, plate, ridge)