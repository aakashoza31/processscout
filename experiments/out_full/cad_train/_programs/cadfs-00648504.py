import sand3d as s3d
OUTER_HALF_WIDTH = 20.5
OUTER_HALF_DEPTH = 11.5
INNER_HALF_WIDTH = 18.5
INNER_HALF_DEPTH = 9.5
EXTRUSION_DEPTH = 74
EXTRUSION_OFFSET = 25
outer = s3d.rect(2 * OUTER_HALF_WIDTH, 2 * OUTER_HALF_DEPTH)
inner = s3d.rect(2 * INNER_HALF_WIDTH, 2 * INNER_HALF_DEPTH)
profile = s3d.cut(s3d.extrude("outer", outer, EXTRUSION_DEPTH), s3d.extrude("inner tool", inner, EXTRUSION_DEPTH))
tube = s3d.at(profile, z=EXTRUSION_OFFSET)
