import sand3d as s3d

OUTER_WIDTH = 45.0
OUTER_DEPTH = 45.0
BODY_HEIGHT = 15.0
CORNER_RADIUS = 2.5
TEXT_SIZE = 10.5
ENGRAVING_DEPTH = 1.0

body = s3d.extrude("Body", s3d.rect(OUTER_WIDTH, OUTER_DEPTH, r=CORNER_RADIUS), BODY_HEIGHT)
text = s3d.extrude("GPS_Engraving", s3d.text("GPS", TEXT_SIZE), ENGRAVING_DEPTH)
text = s3d.at(text, z=BODY_HEIGHT - ENGRAVING_DEPTH)
s3d.cut(body, text)