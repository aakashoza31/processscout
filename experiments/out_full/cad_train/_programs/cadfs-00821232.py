import sand3d as s3d

LENGTH = 228.6
WIDTH = 76.2
THICKNESS = 25.4
HOLE_DIAMETER = 68.58
GROOVE_DEPTH = 5.08
PIN_DIAMETER = 15.24
PIN_LENGTH = 25.4
PLATE_X = -12.7
PIN_OVERLAP = 0.01

plate = s3d.at(s3d.box("plate", LENGTH, WIDTH, THICKNESS), x=PLATE_X)
s3d.hole(plate, HOLE_DIAMETER, on=(PLATE_X, 0))
# Transverse groove start/end x-coordinates from the source sketch, in millimetres.
GROOVE_INTERVALS = [(-96.29, -75.74), (-18.82, 19.28), (78.28, 96.06)]
for x_start, x_end in GROOVE_INTERVALS:
    groove = s3d.at(s3d.box("groove", x_end - x_start, WIDTH + 2, GROOVE_DEPTH), x=PLATE_X + (x_start + x_end) / 2, z=THICKNESS - GROOVE_DEPTH)
    s3d.cut(plate, groove)
pin = s3d.at(s3d.cylinder("pin", PIN_DIAMETER, PIN_LENGTH), x=PLATE_X + LENGTH / 2 - PIN_OVERLAP, y=0, z=THICKNESS / 2, ry=90)
s3d.join(plate, pin)