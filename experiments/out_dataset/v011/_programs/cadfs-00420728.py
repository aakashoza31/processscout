import sand3d as s3d

SIDE_LENGTH = 63.5
HOLE_DIAMETER = 12.7

# Measured hole centres in millimetres, relative to the centred square sketch origin.
HOLE_CENTERS = [(-22.40, 20.34), (20.49, 20.34), (20.49, -22.25), (-22.40, -23.40)]

block = s3d.box("Block", SIDE_LENGTH, SIDE_LENGTH, SIDE_LENGTH)
s3d.hole(block, HOLE_DIAMETER, on=HOLE_CENTERS)