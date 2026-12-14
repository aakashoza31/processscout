import sand3d as s3d

WIDTH = 698.5
HEIGHT = 215.9
THICKNESS = 12.7
LARGE_HOLE_DIAMETER = 15.875
SMALL_HOLE_DIAMETER = 12.7

plate = s3d.extrude("Plate", s3d.rect(WIDTH, HEIGHT), THICKNESS)
# Hole centres after translating the original sketch to centre the plate on x and y.
s3d.hole(plate, LARGE_HOLE_DIAMETER, on=(120.65, -69.85))
s3d.hole(plate, SMALL_HOLE_DIAMETER, on=s3d.grid(1, 2, 0, 165.1).move(x=-323.85))