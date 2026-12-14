import sand3d as s3d

OUTER_HALF = 400
INNER_HALF = 380
DEPTH = 18

frame = s3d.extrude("Square frame", s3d.rect(2 * OUTER_HALF, 2 * OUTER_HALF), DEPTH)
s3d.pocket(frame, s3d.rect(2 * INNER_HALF, 2 * INNER_HALF), depth=DEPTH, on=frame.face("top"))