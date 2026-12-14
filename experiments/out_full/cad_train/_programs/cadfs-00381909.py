import sand3d as s3d

OUTER_RADIUS = 1275.08
INNER_RADIUS = 50.2
DEPTH = 25
SEGMENTS = 256

ring = s3d.tube("ExtrudedSketch", 2 * OUTER_RADIUS, 2 * INNER_RADIUS, DEPTH)
