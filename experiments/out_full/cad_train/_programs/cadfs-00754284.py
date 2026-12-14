import sand3d as s3d

BOTTOM_HALF_WIDTH = 70
BOTTOM_HALF_HEIGHT = 12.5
TOP_HALF_WIDTH = 85
TOP_HALF_HEIGHT = 17.5
LOFT_DEPTH = 150

solid = s3d.loft("LoftedSolid",
    s3d.at(s3d.rect(BOTTOM_HALF_WIDTH * 2, BOTTOM_HALF_HEIGHT * 2), z=0),
    s3d.at(s3d.rect(TOP_HALF_WIDTH * 2, TOP_HALF_HEIGHT * 2), z=LOFT_DEPTH))