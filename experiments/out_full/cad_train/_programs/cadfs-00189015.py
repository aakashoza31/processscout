import sand3d as s3d

BOTTOM_MAJOR_RADIUS = 40
BOTTOM_MINOR_RADIUS = 30
TOP_MAJOR_RADIUS = 60
TOP_MINOR_RADIUS = 42.5
LOFT_HEIGHT = 40

bottom = s3d.ellipse(BOTTOM_MAJOR_RADIUS * 2, BOTTOM_MINOR_RADIUS * 2)
top = s3d.at(s3d.ellipse(TOP_MAJOR_RADIUS * 2, TOP_MINOR_RADIUS * 2), z=LOFT_HEIGHT)
loft = s3d.loft("EllipticalLoft", bottom, top)
