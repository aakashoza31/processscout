import sand3d as s3d

POLYGON_DIAMETER = 20
LOFT_HEIGHT = 50
ELLIPSE_RADIUS_X = 10
ELLIPSE_RADIUS_Y = 5

bottom = s3d.at(s3d.polygon(6, POLYGON_DIAMETER))
top = s3d.at(s3d.ellipse(2 * ELLIPSE_RADIUS_X, 2 * ELLIPSE_RADIUS_Y), z=LOFT_HEIGHT)
shape = s3d.loft("Loft", bottom, top)
