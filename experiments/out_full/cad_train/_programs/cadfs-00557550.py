import sand3d as s3d

OUTER_RADIUS = 35.1
INNER_RADIUS = 33.1
THICKNESS = 5.0
SEGMENT_COUNT = 128

ring = s3d.tube("ParametricRing", 2 * OUTER_RADIUS, 2 * INNER_RADIUS, THICKNESS)
s3d.at(ring, z=-THICKNESS / 2)