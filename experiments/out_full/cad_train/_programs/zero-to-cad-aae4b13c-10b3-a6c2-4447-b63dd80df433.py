import sand3d as s3d

BOTTOM_DIAMETER = 10
TOP_DIAMETER = 5
LOFT_OFFSET = 5
POLYGON_COUNT = 6

bottom = s3d.at(s3d.polygon(POLYGON_COUNT, BOTTOM_DIAMETER), z=0)
top = s3d.at(s3d.polygon(POLYGON_COUNT, TOP_DIAMETER), z=LOFT_OFFSET)
solid = s3d.loft("LoftedHexagonalSolid", bottom, top)
