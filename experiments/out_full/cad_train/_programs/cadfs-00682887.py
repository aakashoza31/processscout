import sand3d as s3d

TOOTH_COUNT = 96
OUTER_RADIUS = 19.7
INNER_RADIUS = 16.34
EXTRUSION_DEPTH = 2.0

ring = s3d.extrude("toothed_ring", s3d.polygon(TOOTH_COUNT * 2, OUTER_RADIUS * 2), EXTRUSION_DEPTH)
s3d.hole(ring, INNER_RADIUS * 2)