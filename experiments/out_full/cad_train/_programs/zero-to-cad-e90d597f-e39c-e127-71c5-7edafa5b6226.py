import sand3d as s3d

COUPLER_LENGTH = 80
OUTER_RADIUS = 30
SHAFT_RADIUS = 5

coupler = s3d.tube("coupler", 2 * OUTER_RADIUS, 2 * SHAFT_RADIUS, COUPLER_LENGTH)
