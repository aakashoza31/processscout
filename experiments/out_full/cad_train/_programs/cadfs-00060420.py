import sand3d as s3d
OUTER_MAJOR_RADIUS = 50
OUTER_MINOR_RADIUS = 25
INNER_MAJOR_RADIUS = 45.05
INNER_MINOR_RADIUS = 20.01
DEPTH = 3
outer = s3d.ellipse(OUTER_MAJOR_RADIUS * 2, OUTER_MINOR_RADIUS * 2)
inner = s3d.ellipse(INNER_MAJOR_RADIUS * 2, INNER_MINOR_RADIUS * 2)
profile = s3d.cut(s3d.extrude("outer profile", outer, DEPTH), s3d.extrude("inner tool", inner, DEPTH))