import sand3d as s3d
OUTER_HALF_WIDTH = 25
INNER_HALF_WIDTH = 22
CORNER_RADIUS = 2
EXTRUSION_DEPTH = 200
outer = s3d.extrude("Rounded square tube", s3d.rect(2 * OUTER_HALF_WIDTH, 2 * OUTER_HALF_WIDTH, r=CORNER_RADIUS), EXTRUSION_DEPTH)
inner = s3d.extrude("inner", s3d.rect(2 * INNER_HALF_WIDTH, 2 * INNER_HALF_WIDTH, r=CORNER_RADIUS), EXTRUSION_DEPTH)
s3d.at(inner, z=0)
s3d.cut(outer, inner)
