import sand3d as s3d

OUTER_WIDTH = 25.4
INNER_WIDTH = 19.05
CORNER_RADIUS = 3.175
EXTRUSION_OFFSET = 25.4
EXTRUSION_DEPTH = 467.36

outer = s3d.rect(OUTER_WIDTH, OUTER_WIDTH, r=CORNER_RADIUS)
inner = s3d.rect(INNER_WIDTH, INNER_WIDTH, r=CORNER_RADIUS)
profile = s3d.cut(s3d.extrude("outer", outer, EXTRUSION_DEPTH), s3d.extrude("inner", inner, EXTRUSION_DEPTH))
s3d.at(profile, z=0)