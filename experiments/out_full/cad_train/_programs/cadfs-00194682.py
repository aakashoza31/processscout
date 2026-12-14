import sand3d as s3d

HALF_WIDTH = 29.48
HALF_HEIGHT = 18.95
DEPTH = 12.7

part = s3d.extrude("Part", s3d.rect(HALF_WIDTH, HALF_HEIGHT), DEPTH)