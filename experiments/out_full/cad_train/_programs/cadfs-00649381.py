import sand3d as s3d
BOTTOM_RADIUS = 38.1
TOP_RADIUS = 12.7
HEIGHT = 25.4
HOLE_DIAMETER = 8.89
body = s3d.extrude("Frustum", s3d.circle(2 * BOTTOM_RADIUS), HEIGHT, taper=45)
s3d.hole(body, HOLE_DIAMETER)