import sand3d as s3d

MAJOR_RADIUS = 204
MINOR_RADIUS = 137
BOTTOM_RADIUS = 22.5
BOTTOM_CENTER_Y = 47
LOFT_DEPTH = 94

bottom = s3d.at(s3d.circle(BOTTOM_RADIUS * 2), y=BOTTOM_CENTER_Y - (184.5 - 137) / 2, z=0)
top = s3d.at(s3d.ellipse(MAJOR_RADIUS * 2, MINOR_RADIUS * 2), y=-(184.5 - 137) / 2, z=LOFT_DEPTH)
loft = s3d.loft("Loft", bottom, top)