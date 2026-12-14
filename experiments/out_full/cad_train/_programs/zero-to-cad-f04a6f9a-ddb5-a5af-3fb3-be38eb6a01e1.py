import sand3d as s3d

BASE_WIDTH = 60.0
BASE_HEIGHT = 40.0
BASE_THICKNESS = 4.0
SHAFT_RADIUS = 12.0
SHAFT_HEIGHT = 15.0
HOLE_RADIUS = 5.0
HOLE_DEPTH = 12.0
KNURL_WIDTH = 2.0
KNURL_HEIGHT = 6.0
KNURL_DEPTH = 1.0
KNURL_COUNT = 24
CHAMFER_SIZE = 0.8

base = s3d.box("base", BASE_WIDTH, BASE_HEIGHT, BASE_THICKNESS)
shaft = s3d.cylinder("shaft", 2 * SHAFT_RADIUS, SHAFT_HEIGHT)
s3d.chamfer(shaft, CHAMFER_SIZE, edges="top", angle=30)
shaft = s3d.at(shaft, z=BASE_THICKNESS)
s3d.join(base, shaft)
s3d.hole(base, 2 * HOLE_RADIUS, depth=HOLE_DEPTH, on=(0, 0, BASE_THICKNESS + SHAFT_HEIGHT))
ribs = s3d.at(s3d.box("knurl rib", KNURL_WIDTH, KNURL_HEIGHT, KNURL_DEPTH), z=BASE_THICKNESS + SHAFT_HEIGHT)
s3d.join(base, s3d.at(ribs, on=s3d.ring(KNURL_COUNT, SHAFT_RADIUS + KNURL_DEPTH / 2)))