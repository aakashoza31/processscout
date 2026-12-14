import sand3d as s3d

OUTER_RADIUS = 55
INNER_RADIUS = 52
HEIGHT = 60
BOTTOM_THICKNESS = 3
SIDE_COUNT = 6

cup = s3d.extrude("Hexagonal cup", s3d.polygon(SIDE_COUNT, OUTER_RADIUS * 2), HEIGHT)
s3d.pocket(cup, s3d.polygon(SIDE_COUNT, INNER_RADIUS * 2), depth=HEIGHT - BOTTOM_THICKNESS, on=cup.face("top"))