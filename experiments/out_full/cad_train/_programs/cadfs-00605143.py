import sand3d as s3d

INNER_RADIUS = 12.7
OUTER_RADIUS = 14.2875
WALL_HEIGHT = 12.7

ring = s3d.tube("ParametricRing", 2 * OUTER_RADIUS, 2 * INNER_RADIUS, WALL_HEIGHT)
