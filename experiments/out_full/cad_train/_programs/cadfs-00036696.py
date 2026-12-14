import sand3d as s3d

OUTER_RADIUS = 33
BODY_HEIGHT = 10

body = s3d.extrude("ParametricDisk", s3d.circle(2 * OUTER_RADIUS), BODY_HEIGHT)