import sand3d as s3d

STRAIGHT_LENGTH = 342.9
OUTER_RADIUS = 50.8
INNER_RADIUS = 47.625
EXTRUSION_DEPTH = 12.7

outer = s3d.extrude("outer", s3d.slot(STRAIGHT_LENGTH + 2 * OUTER_RADIUS, 2 * OUTER_RADIUS), EXTRUSION_DEPTH)
inner = s3d.extrude("inner", s3d.slot(STRAIGHT_LENGTH + 2 * INNER_RADIUS, 2 * INNER_RADIUS), EXTRUSION_DEPTH)
outer = s3d.at(outer, rz=90)
inner = s3d.at(inner, rz=90)
s3d.cut(outer, inner)