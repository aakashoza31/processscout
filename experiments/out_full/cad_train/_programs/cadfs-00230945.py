import sand3d as s3d

OUTER_RADIUS = 17.5
INNER_RADIUS = 16.8
THICKNESS = 0.3

ring = s3d.extrude("triangular_ring", s3d.polygon(3, 2 * OUTER_RADIUS), THICKNESS)
inner = s3d.extrude("inner_tool", s3d.polygon(3, 2 * INNER_RADIUS), THICKNESS)
s3d.cut(ring, inner)
