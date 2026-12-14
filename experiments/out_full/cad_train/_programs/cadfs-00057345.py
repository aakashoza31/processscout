import sand3d as s3d

OUTER_SIDE = 609.6
INNER_SIDE = 508.0
THICKNESS = 19.05
CORNER_RADIUS = 38.1

frame = s3d.extrude("RoundedFrame", s3d.rect(OUTER_SIDE, OUTER_SIDE, r=CORNER_RADIUS), THICKNESS)
s3d.pocket(frame, s3d.rect(INNER_SIDE, INNER_SIDE), depth=THICKNESS + 2)
