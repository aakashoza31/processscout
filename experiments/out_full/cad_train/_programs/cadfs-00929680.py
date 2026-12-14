import sand3d as s3d

OUTER_RADIUS = 5.9055
BODY_LENGTH = 146.05
HOLE_RADIUS = 1.9939
HOLE_POSITION = -52.324
HOLE_DEPTH = 25.4

body = s3d.at(s3d.cylinder("MainBody", OUTER_RADIUS * 2, BODY_LENGTH), rx=90)
s3d.hole(body, HOLE_RADIUS * 2, on=s3d.Frame((0, HOLE_POSITION, 0), normal=(0, 0, 1)), depth=HOLE_DEPTH)