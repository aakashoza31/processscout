import sand3d as s3d

OUTER_SIDE = 25.4
INNER_SIDE = 19.05
EXTRUSION_DEPTH = 406.4
EXTRUSION_OFFSET = 25.4

outer = s3d.rect(OUTER_SIDE, OUTER_SIDE)
inner = s3d.rect(INNER_SIDE, INNER_SIDE)
profile = s3d.cut(s3d.extrude("outer profile", outer, EXTRUSION_DEPTH), s3d.extrude("inner tool", inner, EXTRUSION_DEPTH))
tube = s3d.at(profile, z=EXTRUSION_OFFSET)