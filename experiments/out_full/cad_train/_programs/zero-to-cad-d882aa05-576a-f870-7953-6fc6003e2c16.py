import sand3d as s3d

BOTTOM_DIAMETER = 40.0
TOP_SIDE = 60.0
HEIGHT = 80.0

base = s3d.circle(BOTTOM_DIAMETER)
top = s3d.at(s3d.rect(TOP_SIDE, TOP_SIDE), z=HEIGHT)
loft = s3d.loft("Loft", base, top)