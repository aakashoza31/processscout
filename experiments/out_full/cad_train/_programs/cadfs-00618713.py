import sand3d as s3d

RADIUS = 16.1544
HEIGHT = 25.4
BASE_OFFSET = 25.4
FILLET_RADIUS = 10.16

body = s3d.extrude("FilletedExtrusion", s3d.circle(2 * RADIUS), HEIGHT)
s3d.fillet(body, FILLET_RADIUS, edges="top")
s3d.at(body, z=0)