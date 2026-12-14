import sand3d as s3d

BASE_WIDTH = 80.0
BASE_DEPTH = 60.0
MID_RADIUS = 30.0
MID_HEIGHT = 30.0
TOP_WIDTH = 40.0
TOP_DEPTH = 30.0
TOTAL_HEIGHT = 80.0

base = s3d.rect(BASE_WIDTH, BASE_DEPTH)
mid = s3d.at(s3d.circle(MID_RADIUS * 2), z=MID_HEIGHT)
top = s3d.at(s3d.rect(TOP_WIDTH, TOP_DEPTH), z=TOTAL_HEIGHT)
loft = s3d.loft("Loft", base, mid, top)