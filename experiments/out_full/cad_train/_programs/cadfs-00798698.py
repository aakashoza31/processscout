import sand3d as s3d

SIDE = 19.05
DEPTH = 6.35
OFFSET_DISTANCE = 25.4
FILLET_RADIUS = 3.175
FILLET_SEGMENTS = 8

part = s3d.extrude("Part", s3d.rect(SIDE / 2, SIDE / 2), DEPTH / 2)