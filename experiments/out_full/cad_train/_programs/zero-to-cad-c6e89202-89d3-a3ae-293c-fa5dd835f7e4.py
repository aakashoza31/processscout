import sand3d as s3d

DIAMETER = 60
HEIGHT = 30
BASE_HEIGHT = 18
RIM_WIDTH = 4
TOP_DIAMETER = 10
HOLE_DIAMETER = 4

body = s3d.cylinder("body", DIAMETER, BASE_HEIGHT)
center = s3d.at(s3d.cone("taper", DIAMETER - 2 * RIM_WIDTH, HEIGHT - BASE_HEIGHT, d2=TOP_DIAMETER), z=BASE_HEIGHT)
s3d.join(body, center)
