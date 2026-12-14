import sand3d as s3d

BASE_WIDTH = 10
BASE_DEPTH = 10
BASE_HEIGHT = 10
RECT_WIDTH = 8
RECT_DEPTH = 2
RECT_HEIGHT = 10

base = s3d.box("base", BASE_WIDTH, BASE_DEPTH, BASE_HEIGHT)
rect = s3d.at(s3d.box("rect", RECT_WIDTH, RECT_DEPTH, RECT_HEIGHT), y=BASE_DEPTH / 2 - RECT_DEPTH / 2)
s3d.join(base, rect)