import sand3d as s3d

OUTER_RADIUS = 30
PENTAGON_RADIUS = 25
HEIGHT = 20

loft = s3d.loft("Loft", s3d.at(s3d.polygon(5, PENTAGON_RADIUS), z=0), s3d.at(s3d.circle(2 * OUTER_RADIUS), z=HEIGHT))