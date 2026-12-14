import sand3d as s3d
OUTER_RADIUS = 57.15
INNER_RADIUS = 38.1
CENTER_OFFSET = 57.15
EXTRUSION_DEPTH = 12.7
EXTRUSION_OFFSET = 25.4
left = s3d.extrude("LeftRing", s3d.circle(OUTER_RADIUS * 2), EXTRUSION_DEPTH)
left = s3d.cut(left, s3d.cylinder("LeftInner", INNER_RADIUS * 2, EXTRUSION_DEPTH))
right = s3d.extrude("RightRing", s3d.circle(OUTER_RADIUS * 2), EXTRUSION_DEPTH)
right = s3d.cut(right, s3d.cylinder("RightInner", INNER_RADIUS * 2, EXTRUSION_DEPTH))
left = s3d.at(left, x=-CENTER_OFFSET, z=EXTRUSION_OFFSET)
right = s3d.at(right, x=CENTER_OFFSET, z=EXTRUSION_OFFSET)
figure = s3d.merge(left, right)
