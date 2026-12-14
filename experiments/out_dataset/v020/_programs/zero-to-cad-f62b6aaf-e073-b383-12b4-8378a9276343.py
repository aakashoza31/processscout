import sand3d as s3d

WIDTH = 80.0
HEIGHT = 50.0
THICKNESS = 6.0
BASE_LENGTH = 30.0
TRIANGLE_HEIGHT = 20.0
CHAMFER = 0.5
DIAMETER = 5.0
OFFSET_X = 10.0
OFFSET_Y = 0.0

plate = s3d.extrude("WallMountSupport", s3d.poly([
    (-WIDTH / 2, -HEIGHT / 2),
    (WIDTH / 2 + BASE_LENGTH, -HEIGHT / 2),
    (WIDTH / 2, -HEIGHT / 2 + TRIANGLE_HEIGHT),
    (WIDTH / 2, HEIGHT / 2),
    (-WIDTH / 2, HEIGHT / 2),
]), THICKNESS)
s3d.chamfer(plate, CHAMFER)
s3d.hole(plate, DIAMETER, on=(OFFSET_X, OFFSET_Y))
s3d.at(plate, x=-BASE_LENGTH / 2, y=0)