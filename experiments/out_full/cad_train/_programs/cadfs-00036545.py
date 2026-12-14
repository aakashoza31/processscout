import sand3d as s3d

OUTER_WIDTH = 60
OUTER_LENGTH = 100
INNER_WIDTH = 58
INNER_LENGTH = 98
CORNER_RADIUS = 5
BASE_DEPTH = 5
TOP_DEPTH = 1

base = s3d.extrude("base", s3d.rect(OUTER_WIDTH, OUTER_LENGTH, r=CORNER_RADIUS), BASE_DEPTH)
base = s3d.at(base, z=0)
top = s3d.extrude("top", s3d.rect(INNER_WIDTH, INNER_LENGTH, r=CORNER_RADIUS), TOP_DEPTH)
top = s3d.at(top, z=BASE_DEPTH)
s3d.join(base, top)