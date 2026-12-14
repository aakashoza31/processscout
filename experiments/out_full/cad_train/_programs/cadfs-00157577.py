import sand3d as s3d

TOP_SIDE = 21.0
BOTTOM_SIDE = 35.0
LOFT_DEPTH = 28.0

body = s3d.extrude("LoftedSquare", s3d.rect(BOTTOM_SIDE, BOTTOM_SIDE), LOFT_DEPTH, taper=14.04)