import sand3d as s3d

CYL_RADIUS = 20.0
CYL_HEIGHT = 40.0
HEX_RADIUS = 25.0

bottom = s3d.circle(CYL_RADIUS * 2)
top = s3d.at(s3d.polygon(6, HEX_RADIUS * 2), z=CYL_HEIGHT)
loft = s3d.loft("Loft", bottom, top)
