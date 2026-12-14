import sand3d as s3d
BOTTOM_SIDE = 50.8
TOP_SIDE = BOTTOM_SIDE / 2
HEIGHT = 25.4
part = s3d.extrude("LoftedSquare", s3d.rect(BOTTOM_SIDE, BOTTOM_SIDE), HEIGHT, taper=26.57)
