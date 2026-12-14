import sand3d as s3d

HEIGHT = 15.0
RECTANGLE_WIDTH = 40
RECTANGLE_DEPTH = 30
CIRCLE_RADIUS = 20

loft = s3d.loft("loft", s3d.at(s3d.rect(RECTANGLE_WIDTH, RECTANGLE_DEPTH), z=0), s3d.at(s3d.circle(CIRCLE_RADIUS * 2), z=HEIGHT))