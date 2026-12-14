import sand3d as s3d

LOFT_DEPTH = 127.0
TOP_CENTER_OFFSET = 28.29
BOTTOM_RADIUS = 6.35
TOP_RADIUS = 9.525

loft = s3d.loft("Loft",
    s3d.at(s3d.circle(BOTTOM_RADIUS * 2), z=0),
    s3d.at(s3d.circle(TOP_RADIUS * 2), y=TOP_CENTER_OFFSET, z=LOFT_DEPTH),
)