import sand3d as s3d

OUTER_RADIUS = 4.7625
INNER_RADIUS = 1.8415
EXTRUSION_DEPTH = 200
SEGMENT_COUNT = 96

ring = s3d.extrude("AnnularExtrusion", s3d.circle(2 * OUTER_RADIUS), EXTRUSION_DEPTH)
s3d.hole(ring, 2 * INNER_RADIUS)
