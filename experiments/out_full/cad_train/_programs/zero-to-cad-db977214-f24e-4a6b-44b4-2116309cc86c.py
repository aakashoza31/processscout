import sand3d as s3d

BASE_WIDTH = 80
BASE_DEPTH = 40
BASE_HEIGHT = 6
WEB_WIDTH = 80
WEB_DEPTH = 10
WEB_HEIGHT = 20

profile = s3d.poly([(0, -BASE_DEPTH / 2), (0, BASE_DEPTH / 2), (-BASE_HEIGHT, BASE_DEPTH / 2), (-BASE_HEIGHT, WEB_DEPTH / 2), (-(BASE_HEIGHT + WEB_HEIGHT), WEB_DEPTH / 2), (-(BASE_HEIGHT + WEB_HEIGHT), -WEB_DEPTH / 2), (-BASE_HEIGHT, -WEB_DEPTH / 2), (-BASE_HEIGHT, -BASE_DEPTH / 2)])
part = s3d.extrude("mesh", profile, BASE_WIDTH, both=True)
part = s3d.at(part, ry=90, z=BASE_WIDTH / 2)
