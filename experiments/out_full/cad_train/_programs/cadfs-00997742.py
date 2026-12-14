import sand3d as s3d

MAJOR_RADIUS = 76.77
MINOR_RADIUS = 41.73
BODY_DEPTH = 25.4
TEXT_SIZE = 25.0
TEXT_DEPTH = BODY_DEPTH + 2.0

body = s3d.extrude("Elliptical engraved solid", s3d.ellipse(MAJOR_RADIUS * 2, MINOR_RADIUS * 2), BODY_DEPTH)
text = s3d.extrude("Engraving cutter", s3d.text("17_113", TEXT_SIZE), TEXT_DEPTH, both=True)
s3d.cut(body, text)