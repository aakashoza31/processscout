import sand3d as s3d

PART_WIDTH = 3810.0
PART_HEIGHT = 2794.0
BASE_DEPTH = 25.4
CORNER_RADIUS = 812.8
RAISED_DEPTH = 25.4
STRIP_START_X = 1854.2
STRIP_WIDTH = PART_WIDTH - STRIP_START_X
STRIP_HEIGHT = BASE_DEPTH

base = s3d.box("Base", PART_WIDTH, PART_HEIGHT, BASE_DEPTH)
corner_profile = s3d.poly([(0, 0), (CORNER_RADIUS, 0), s3d.arc(center=(0, 0), r=CORNER_RADIUS, start=0, end=90)])
corner = s3d.at(s3d.extrude("RaisedCorner", corner_profile, RAISED_DEPTH), x=-PART_WIDTH/2, y=-PART_HEIGHT/2, z=BASE_DEPTH)
strip_profile = s3d.rect(STRIP_WIDTH, STRIP_HEIGHT)
strip = s3d.at(s3d.extrude("RaisedStrip", strip_profile, RAISED_DEPTH), x=(STRIP_START_X - PART_WIDTH/2 + PART_WIDTH/2)/2, y=-PART_HEIGHT/2 + STRIP_HEIGHT/2, z=BASE_DEPTH)
s3d.join(base, corner, strip)