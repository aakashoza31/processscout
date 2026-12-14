import sand3d as s3d
OUTER_HALF_WIDTH = 47.5
OUTER_WIDTH = 2 * OUTER_HALF_WIDTH
OUTER_DEPTH = 95
LETTER_DEPTH = 2.5
LABEL = "Ben"
body = s3d.box("Body", OUTER_WIDTH, OUTER_WIDTH, OUTER_DEPTH)
side_frame = s3d.Frame((OUTER_HALF_WIDTH, 0, OUTER_DEPTH / 2), normal=(1, 0, 0), up=(0, 1, 0))
lettering = s3d.extrude("Ben", s3d.text(LABEL, OUTER_WIDTH * 0.24), LETTER_DEPTH, on=side_frame)
s3d.join(body, lettering)