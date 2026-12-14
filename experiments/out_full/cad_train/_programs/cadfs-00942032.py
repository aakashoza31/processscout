import sand3d as s3d

HALF_LENGTH = 15
HALF_WIDTH = 4
EXTRUSION_DEPTH = 10

# Sketch hole centers (mm), rounded to 0.01; diameters step up from left to right.
HOLE_CENTERS = [(-10.52, 0), (-3.99, 0), (4.23, 0), (10.70, 0)]
HOLE_DIAMETERS = [3, 3.25, 3.5, 3.75]

block = s3d.box("Perforated block", 2 * HALF_LENGTH, 2 * HALF_WIDTH, EXTRUSION_DEPTH)
s3d.hole(block, HOLE_DIAMETERS[0], on=HOLE_CENTERS[0])
s3d.hole(block, HOLE_DIAMETERS[1], on=HOLE_CENTERS[1])
s3d.hole(block, HOLE_DIAMETERS[2], on=HOLE_CENTERS[2])
s3d.hole(block, HOLE_DIAMETERS[3], on=HOLE_CENTERS[3])