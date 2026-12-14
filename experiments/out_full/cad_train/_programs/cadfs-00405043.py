import sand3d as s3d
OUTER_RADIUS = 17.32
INNER_RADIUS = 10.5
DEPTH = 20.0
CENTER_X = -0.833
CENTER_Y = 1.44
outer = s3d.extrude("outer", s3d.polygon(6, OUTER_RADIUS * 2), DEPTH)
inner = s3d.extrude("inner", s3d.circle(INNER_RADIUS * 2), DEPTH)
ring = s3d.cut(outer, inner)
s3d.transform(ring, rx=0, rz=-30)
