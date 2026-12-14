import sand3d as s3d

INNER_SIDE = 24
OUTER_SIDE = 27
MAIN_DEPTH = 25
FRONT_DEPTH = 5

front = s3d.extrude("front", s3d.rect(OUTER_SIDE, OUTER_SIDE), FRONT_DEPTH)
body = s3d.at(s3d.extrude("body", s3d.rect(INNER_SIDE, INNER_SIDE), MAIN_DEPTH), z=FRONT_DEPTH)
s3d.join(front, body)
