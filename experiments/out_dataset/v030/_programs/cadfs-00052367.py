import sand3d as s3d

OUTER_RADIUS = 2.38
INNER_RADIUS = 1.5875
EXTRUSION_DEPTH = 13.716
HALF_DEPTH = EXTRUSION_DEPTH / 2
SEGMENT_COUNT = 96

ring = s3d.extrude("AnnularExtrusion", s3d.circle(OUTER_RADIUS * 2), EXTRUSION_DEPTH)
s3d.hole(ring, INNER_RADIUS * 2)
s3d.at(ring, z=0)