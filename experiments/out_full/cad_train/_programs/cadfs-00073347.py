import sand3d as s3d

BASE_SIDE = 15.0
BASE_HEIGHT = 2.0
BODY_SIDE = 13.0
BODY_HEIGHT = 15.0
BORE_DIAMETER = 3.5
COUNTERBORE_DIAMETER = 10.0
COUNTERBORE_DEPTH = 14.0
SIDE_HOLE_DIAMETER = 3.5
SIDE_HOLE_HEIGHT = 11.5

total_height = BASE_HEIGHT + BODY_HEIGHT
base = s3d.extrude("base", s3d.rect(BASE_SIDE, BASE_SIDE), BASE_HEIGHT)
body = s3d.at(s3d.extrude("body", s3d.rect(BODY_SIDE, BODY_SIDE), BODY_HEIGHT), z=BASE_HEIGHT)
s3d.join(base, body)
s3d.hole(base, BORE_DIAMETER, cbore=(COUNTERBORE_DIAMETER, COUNTERBORE_DEPTH), on=s3d.Frame((0, 0, total_height)))
s3d.hole(base, SIDE_HOLE_DIAMETER, on=s3d.Frame((0, 0, SIDE_HOLE_HEIGHT)).turn(rx=90))