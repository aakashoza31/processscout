import sand3d as s3d

WIDTH = 71.79
DEPTH = 62.08
HEIGHT = 59.436
HOLE_DIAMETER = 5.1054

plate = s3d.box("Part", WIDTH, DEPTH, HEIGHT)
# Hole centres translated from the original sketch into the centred plate coordinates.
HOLE_CENTRES = [(-17.75, 1.33), (3.17, -6.89), (14.58, 13.52)]
s3d.hole(plate, HOLE_DIAMETER, on=HOLE_CENTRES)