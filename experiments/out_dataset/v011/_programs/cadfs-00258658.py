import sand3d as s3d

OUTER_RADIUS = 34.925
INNER_RADIUS = 22.225
EXTRUSION_DEPTH = 254
SEGMENT_COUNT = 128

ring = s3d.extrude("AnnularExtrusion", s3d.circle(2 * OUTER_RADIUS), EXTRUSION_DEPTH)
s3d.hole(ring, 2 * INNER_RADIUS)
