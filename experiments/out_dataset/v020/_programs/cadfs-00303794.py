import sand3d as s3d
OUTER_RADIUS = 11
INNER_RADIUS = 10.5
EXTRUSION_DEPTH = 76.2
OFFSET_DISTANCE = 25
SEGMENT_COUNT = 128

annulus = s3d.extrude("ExtrudedAnnulus", s3d.circle(2 * OUTER_RADIUS), EXTRUSION_DEPTH)
s3d.hole(annulus, 2 * INNER_RADIUS)
