import sand3d as s3d

SMALL_RADIUS = 12.7
LARGE_RADIUS = 25.4
PLANE_OFFSET = 127
TOP_CENTER_OFFSET = -101.6

bottom = s3d.at(s3d.circle(SMALL_RADIUS * 2), x=0, y=0, z=0, rx=-90)
top = s3d.at(s3d.circle(LARGE_RADIUS * 2), x=0, y=TOP_CENTER_OFFSET, z=PLANE_OFFSET)
loft = s3d.loft("Loft", bottom, top)
s3d.transform(loft, y=PLANE_OFFSET / 2, z=SMALL_RADIUS)