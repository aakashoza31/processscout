import sand3d as s3d

WIDTH = 20
HEIGHT = 20
THICKNESS = 10
HOLE_DIAMETER = 15

# Hole centre offset from the plate centre, in millimetres.
HOLE_POSITION = (-0.97, 0)

plate = s3d.box("Square plate with circular through-hole", WIDTH, HEIGHT, THICKNESS)
s3d.hole(plate, HOLE_DIAMETER, on=HOLE_POSITION)