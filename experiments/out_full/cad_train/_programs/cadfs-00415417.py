import sand3d as s3d

OUTER_SIDE = 200
INNER_SIDE = 150
THICKNESS = 1

frame = s3d.extrude("Square frame", s3d.rect(OUTER_SIDE, OUTER_SIDE), THICKNESS)
s3d.pocket(frame, s3d.rect(INNER_SIDE, INNER_SIDE), depth=THICKNESS)