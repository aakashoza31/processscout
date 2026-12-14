import sand3d as s3d

LEFT_CENTER_X = 0
RIGHT_CENTER_X = 314
INNER_RADIUS = 6
OUTER_RADIUS = 7.5
EXTRUSION_DEPTH = 6

LENGTH = RIGHT_CENTER_X - LEFT_CENTER_X
CENTER_X = (LEFT_CENTER_X + RIGHT_CENTER_X) / 2

outer = s3d.slot(LENGTH + 2 * OUTER_RADIUS, 2 * OUTER_RADIUS)
inner = s3d.slot(LENGTH + 2 * INNER_RADIUS, 2 * INNER_RADIUS)
ring = s3d.extrude("ExtrudedCapsuleRing", outer, EXTRUSION_DEPTH)
inner_tool = s3d.extrude("inner cut", inner, EXTRUSION_DEPTH)
s3d.cut(ring, inner_tool)
s3d.at(ring, x=CENTER_X)