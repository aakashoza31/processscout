import sand3d as s3d

INNER_RADIUS = 10
OUTER_RADIUS = 20
HEIGHT = 15
POLYGON_SIDES = 8

base = s3d.circle(INNER_RADIUS * 2)
top = s3d.at(s3d.polygon(POLYGON_SIDES, OUTER_RADIUS), z=HEIGHT)
part = s3d.loft("Loft", s3d.at(base), top)
