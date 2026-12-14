import sand3d as s3d
OUTER_RADIUS = 38.1
MIDDLE_RADIUS = 31.75
INNER_RADIUS = 25.4
OUTER_DEPTH = 25.4
MIDDLE_DEPTH = 31.75
INNER_DEPTH = 19.05
HOLE_RADIUS = 3.175
HOLE_OFFSET = 19.05
body = s3d.cylinder("outer", OUTER_RADIUS * 2, OUTER_DEPTH)
mid = s3d.cylinder("middle", MIDDLE_RADIUS * 2, MIDDLE_DEPTH)
inner = s3d.cylinder("inner", INNER_RADIUS * 2, INNER_DEPTH)
s3d.join(body, mid, inner)
s3d.hole(body, HOLE_RADIUS * 2, depth=MIDDLE_DEPTH, on=s3d.ring(4, HOLE_OFFSET))
s3d.hole(body, HOLE_RADIUS * 2, depth=MIDDLE_DEPTH, on=(0, 0))