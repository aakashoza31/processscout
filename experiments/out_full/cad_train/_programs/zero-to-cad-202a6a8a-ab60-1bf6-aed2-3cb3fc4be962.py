import sand3d as s3d

WIDTH = 70.0
THICKNESS = 6.0
HEIGHT = 20.0
CHAMFER = 0.5
NOTCH_RADIUS = 5.0
NOTCH_OFFSET = 10.0
HOLE1_POSITION = 25.0
HOLE_DIAMETER = 3.0
HOLE2_POSITION = 50.0

plate = s3d.box("plate", WIDTH, THICKNESS, HEIGHT)
bulge = s3d.at(s3d.extrude("bulge", s3d.circle(NOTCH_RADIUS * 2), HEIGHT), x=WIDTH / 2 - NOTCH_OFFSET)
s3d.join(plate, bulge)
s3d.chamfer(plate, CHAMFER)
s3d.hole(plate, HOLE_DIAMETER, on=[(HOLE1_POSITION - WIDTH / 2, 0), (HOLE2_POSITION - WIDTH / 2, 0)])