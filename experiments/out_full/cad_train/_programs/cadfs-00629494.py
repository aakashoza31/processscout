import sand3d as s3d

HALF_CENTER_LENGTH = 68.2625
OUTER_RADIUS = 4.7625
INNER_RADIUS = 3.175
EXTRUSION_DEPTH = 4.7625
OFFSET_DISTANCE = 25.4

outer = s3d.extrude("CapsuleLoop", s3d.slot(2 * (HALF_CENTER_LENGTH + OUTER_RADIUS), 2 * OUTER_RADIUS), EXTRUSION_DEPTH)
inner = s3d.extrude("inner_tool", s3d.slot(2 * (HALF_CENTER_LENGTH + INNER_RADIUS), 2 * INNER_RADIUS), EXTRUSION_DEPTH)
loop = s3d.cut(outer, inner)