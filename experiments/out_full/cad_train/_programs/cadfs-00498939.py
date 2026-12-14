import sand3d as s3d

BASE_WIDTH = 116.79
BASE_DEPTH = 79.97
BASE_HEIGHT = 50.8
UPPER_HEIGHT = 25.4

# Triangle outline vertices, expressed relative to the full footprint's bounding-box centre, in millimetres.
TRIANGLE_OUTLINE = [(-71.97, 59.97), (71.97, 63.11), (2.71, -63.11)]
BASE_CENTER_X = 0.00018
BASE_CENTER_Y = 21.56

base = s3d.box("Part", BASE_WIDTH, BASE_DEPTH, BASE_HEIGHT)
base = s3d.at(base, x=BASE_CENTER_X, y=BASE_CENTER_Y)
upper = s3d.extrude("UpperSection", s3d.poly(TRIANGLE_OUTLINE), UPPER_HEIGHT)
upper = s3d.at(upper, z=BASE_HEIGHT)
s3d.join(base, upper)