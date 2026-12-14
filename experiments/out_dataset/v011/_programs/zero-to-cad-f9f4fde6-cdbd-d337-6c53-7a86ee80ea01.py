import sand3d as s3d

BASE_WIDTH = 70
BASE_HEIGHT = 45
LOFT_OFFSET = 8
TOP_HEIGHT = 30
HOLE_RADIUS = 2

bottom = s3d.at(s3d.rect(BASE_WIDTH, BASE_HEIGHT), on=s3d.Frame((0, 0, 0), normal=(0, -1, 0)))
top = s3d.at(s3d.rect(BASE_WIDTH, TOP_HEIGHT), on=s3d.Frame((0, -LOFT_OFFSET, 0), normal=(0, -1, 0)))
base = s3d.loft("Base", bottom, top)
s3d.hole(base, HOLE_RADIUS * 2, on=s3d.Frame((0, 4, 10), normal=(0, -1, 0)))