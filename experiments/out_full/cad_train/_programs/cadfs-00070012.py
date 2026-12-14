import sand3d as s3d

HALF_WIDTH = 8.382
TOP_Y = 15.875
BOTTOM_Y = -15.875
NOTCH_Y = 10.32
PLATE_THICKNESS = 1.5875
POST_RADIUS = 3.175
POST_CENTER_Y = -7.9375
POST_HEIGHT = 28.575

plate = s3d.extrude("Plate", s3d.poly([(-HALF_WIDTH, -NOTCH_Y), (-HALF_WIDTH, TOP_Y), (HALF_WIDTH, NOTCH_Y), (HALF_WIDTH, BOTTOM_Y)]), PLATE_THICKNESS)
plate = s3d.at(plate, z=0)
post = s3d.at(s3d.cylinder("Post", 2 * POST_RADIUS, POST_HEIGHT), y=POST_CENTER_Y, z=PLATE_THICKNESS)
s3d.join(plate, post)