import sand3d as s3d

BASE_SIDE = 6.0
MIDDLE_SIDE = 3.0
TOP_SIDE = 2.0
BASE_DEPTH = 5.5
STEP_DEPTH = 2.5

base = s3d.extrude("base", s3d.rect(BASE_SIDE, BASE_SIDE), BASE_DEPTH)
middle = s3d.at(s3d.extrude("middle", s3d.rect(MIDDLE_SIDE, MIDDLE_SIDE), STEP_DEPTH), z=BASE_DEPTH)
top = s3d.at(s3d.extrude("top", s3d.rect(TOP_SIDE, TOP_SIDE), STEP_DEPTH), z=BASE_DEPTH + STEP_DEPTH)
s3d.join(base, middle, top)