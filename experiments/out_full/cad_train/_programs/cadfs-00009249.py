import sand3d as s3d

OUTER_SIDE = 2 * 304.8
INNER_SIDE = 2 * 254
DEPTH = 12.7

frame = s3d.extrude("Rectangular_Frame", s3d.rect(OUTER_SIDE, OUTER_SIDE), DEPTH)
s3d.pocket(frame, s3d.rect(INNER_SIDE, INNER_SIDE), depth=DEPTH)
s3d.transform(frame, z=-DEPTH / 2)
