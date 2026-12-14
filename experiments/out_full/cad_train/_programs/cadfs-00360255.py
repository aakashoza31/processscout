import sand3d as s3d
WIDTH = 75.0
HEIGHT = 60.0
DEPTH = 50.0
HOLE_DIAMETER = 5.0
# Centered sketch coordinates of the five source hole centers, rounded to 0.01 mm.
HOLE_CENTERS = [(-19.84, -13.71), (-23.34, 8.47), (-4.19, 20.19), (13.97, 6.96), (8.68, -14.86)]
block = s3d.extrude("RoundedBlock", s3d.rect(WIDTH, HEIGHT), DEPTH)
s3d.hole(block, HOLE_DIAMETER, on=HOLE_CENTERS)