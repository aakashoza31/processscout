import sand3d as s3d

WIDTH = 10.5
TOP_DEPTH = 21.0
BOTTOM_DEPTH = 35.0
HEIGHT = 28.0

base = s3d.rect(WIDTH, BOTTOM_DEPTH)
top = s3d.at(s3d.rect(WIDTH, TOP_DEPTH), z=HEIGHT)
part = s3d.loft("Loft", base, top)
