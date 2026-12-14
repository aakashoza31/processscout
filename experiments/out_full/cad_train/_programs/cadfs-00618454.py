import sand3d as s3d

HEIGHT = 30.0
OUTER_RADIUS = 12.5
WAIST_RADIUS = 8.0
HOLE_SIDE = 3.25

profile = s3d.poly([(0, 0), (OUTER_RADIUS, 0), s3d.spline([(OUTER_RADIUS, 0), (WAIST_RADIUS, HEIGHT / 2), (OUTER_RADIUS, HEIGHT)], tangents=((-0.30, 1), (0.30, 1))), (0, HEIGHT)])
body = s3d.revolve("RevolvedBody", profile)
cutter = s3d.extrude("SquareThroughHole", s3d.rect(HOLE_SIDE, HOLE_SIDE), HEIGHT * 2)
cutter = s3d.at(cutter, z=-HEIGHT / 2)
s3d.cut(body, cutter)