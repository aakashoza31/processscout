import sand3d as s3d

BASE_LENGTH = 60.0
BASE_WIDTH = 50.0
BASE_HEIGHT = 60.0
SIDE_EXTENSION = 25.0
HOLE_RADIUS = 10.0
HOLE_DEPTH = 25.0

overall_length = BASE_LENGTH + SIDE_EXTENSION
overall_center_x = SIDE_EXTENSION / 2
hole_center_x = -SIDE_EXTENSION / 2 - overall_center_x
body = s3d.box("Body", overall_length, BASE_WIDTH, BASE_HEIGHT)
s3d.hole(body, 2 * HOLE_RADIUS, depth=HOLE_DEPTH, on=(hole_center_x, 0, BASE_HEIGHT))