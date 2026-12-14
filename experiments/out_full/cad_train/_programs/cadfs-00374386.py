import sand3d as s3d
OUTER_LENGTH = 180.0
FRAME_OFFSET = 1.2
INNER_LENGTH = OUTER_LENGTH - 2.0 * FRAME_OFFSET
DEPTH = 0.2
outer = s3d.extrude("frame", s3d.rect(OUTER_LENGTH, OUTER_LENGTH), DEPTH)
s3d.pocket(outer, s3d.rect(INNER_LENGTH, INNER_LENGTH), depth=DEPTH)
