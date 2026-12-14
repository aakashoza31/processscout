import sand3d as s3d

WIDTH = 600
HEIGHT = 448.5 * 2
THICKNESS = 20
UPPER_Y_TOP = 448.5
UPPER_Y_BOTTOM = 153.5
LOWER_Y_TOP = 120.5
LOWER_Y_BOTTOM = -359.5

plate = s3d.box("Plate", WIDTH, HEIGHT, THICKNESS)
upper = s3d.at(s3d.box("Upper raised region", WIDTH, UPPER_Y_TOP - UPPER_Y_BOTTOM, THICKNESS), y=(UPPER_Y_TOP + UPPER_Y_BOTTOM) / 2, z=THICKNESS)
lower = s3d.at(s3d.box("Lower raised region", WIDTH, LOWER_Y_TOP - LOWER_Y_BOTTOM, THICKNESS), y=(LOWER_Y_TOP + LOWER_Y_BOTTOM) / 2, z=THICKNESS)
s3d.join(plate, upper, lower)