import sand3d as s3d

OUTER_RADIUS = 37.23
INNER_RADIUS = 11.8
EXTRUSION_DEPTH = 44.45
OFFSET_DISTANCE = 25.4
SEGMENT_COUNT = 128

ring = s3d.extrude("ParametricRing", s3d.circle(2 * OUTER_RADIUS), EXTRUSION_DEPTH)
s3d.hole(ring, 2 * INNER_RADIUS)
s3d.at(ring, z=0)