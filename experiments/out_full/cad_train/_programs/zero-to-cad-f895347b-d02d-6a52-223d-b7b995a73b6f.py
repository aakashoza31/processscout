import sand3d as s3d

BOTTOM_RADIUS = 30.0
TOP_RADIUS = 20.0
HEIGHT = 20.0

bottom = s3d.at(s3d.polygon(6, 2 * BOTTOM_RADIUS), z=0)
top = s3d.at(s3d.polygon(6, 2 * TOP_RADIUS), z=HEIGHT)
body = s3d.loft("Hexagonal Loft", bottom, top)