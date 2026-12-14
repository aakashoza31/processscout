import sand3d as s3d

WIDTH = 80.4
HEIGHT = 124.25
NOTCH_X = 53.0
NOTCH_Y = 27.75
THICKNESS = 1.651
HOLE_DIAMETER = 2.9464

plate = s3d.extrude("plate", s3d.poly([(-WIDTH / 2, -HEIGHT / 2), (NOTCH_X - WIDTH / 2, -HEIGHT / 2), (WIDTH / 2, NOTCH_Y - HEIGHT / 2), (WIDTH / 2, HEIGHT / 2), (-WIDTH / 2, HEIGHT / 2)]), THICKNESS)
s3d.hole(plate, HOLE_DIAMETER, on=[(-8.7, 34.125), (-10.7, -52.625)])