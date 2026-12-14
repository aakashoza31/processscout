import sand3d as s3d

WIDTH = 114.5
HEIGHT = 113.1
THICKNESS = 3.0
HOLE_DIAMETER = 3.6
HOLE_SPACING = 15.0
NUM_HOLES = 5
RELIEF_RADIUS = 8.0

plate = s3d.extrude("Plate", s3d.ellipse(WIDTH, HEIGHT), THICKNESS)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(1, NUM_HOLES, 0, HOLE_SPACING))
s3d.pocket(plate, s3d.circle(RELIEF_RADIUS * 2), depth=THICKNESS / 2, on=s3d.Frame((WIDTH / 2 - 12.0, 0, THICKNESS)))