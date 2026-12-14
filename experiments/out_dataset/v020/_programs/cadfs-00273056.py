import sand3d as s3d

OUTER_RADIUS = 21.59
INNER_RADIUS = 20.7772
DEPTH = 91.44
SEGMENT_COUNT = 128

wall = s3d.extrude("AnnularExtrusion", s3d.circle(2 * OUTER_RADIUS), DEPTH)
s3d.hole(wall, 2 * INNER_RADIUS)
