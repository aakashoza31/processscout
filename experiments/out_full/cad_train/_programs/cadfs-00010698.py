import sand3d as s3d

OUTER_SIDE = 10
INNER_SIDE = 2 * 4.45
DEPTH = 10

sleeve = s3d.extrude("mesh", s3d.rect(OUTER_SIDE, OUTER_SIDE), DEPTH)
s3d.pocket(sleeve, s3d.rect(INNER_SIDE, INNER_SIDE), depth=DEPTH, on=sleeve.face("top"))