import sand3d as s3d

SIDE_HALF = 70
WALL_THICKNESS = 3
DEPTH = 50

outer = s3d.extrude("OpenBox", s3d.rect(2 * SIDE_HALF, 2 * SIDE_HALF), DEPTH)
s3d.pocket(outer, s3d.rect(2 * (SIDE_HALF - WALL_THICKNESS), 2 * (SIDE_HALF - WALL_THICKNESS)), depth=DEPTH - WALL_THICKNESS, on=outer.face("top"))