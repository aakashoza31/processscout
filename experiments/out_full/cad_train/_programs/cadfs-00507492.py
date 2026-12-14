import sand3d as s3d
LENGTH = 55.0
OUTER_HALF = 15.0
OUTER_CORNER_RADIUS = 1.5
INNER_HALF = 5.0
INNER_CORNER_RADIUS = 1.0
HOLE_RADIUS = 2.5
HOLE_DEPTH = 2.0
BEVEL_WIDTH = 0.35
BEVEL_ANGLE = 20.0

outer = s3d.extrude("outer", s3d.rect(2 * OUTER_HALF, 2 * OUTER_HALF, r=OUTER_CORNER_RADIUS), LENGTH)
inner = s3d.extrude("inner", s3d.rect(2 * INNER_HALF, 2 * INNER_HALF, r=INNER_CORNER_RADIUS), LENGTH)
outer = s3d.at(outer, ry=90, x=-LENGTH / 2, z=OUTER_HALF)
inner = s3d.at(inner, ry=90, x=-LENGTH / 2, z=OUTER_HALF)
body = s3d.cut(outer, inner)
s3d.chamfer(body, BEVEL_WIDTH, angle=BEVEL_ANGLE)
s3d.hole(body, 2 * HOLE_RADIUS, depth=HOLE_DEPTH, on=s3d.Frame((-LENGTH / 2, 0, 2 * OUTER_HALF)))