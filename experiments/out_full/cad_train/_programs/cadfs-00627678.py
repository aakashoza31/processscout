import sand3d as s3d

LENGTH = 30.0
OUTER_RADIUS = 10.0
WALL = 1.5
INNER_RADIUS = OUTER_RADIUS - WALL
FILLET_RADIUS = 1.0

body = s3d.tube("Prototype 302", 2 * OUTER_RADIUS, 2 * INNER_RADIUS, LENGTH)
body = s3d.at(body, x=-LENGTH / 2, ry=90)
body = s3d.split(body, s3d.Frame((0, 0, 0)), keep="above")
body = s3d.chamfer(body, FILLET_RADIUS, angle=30)