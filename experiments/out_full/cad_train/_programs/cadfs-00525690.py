import sand3d as s3d

OUTER_DIAMETER = 19.5
BODY_DEPTH = 3.302
ENGRAVING_DEPTH = 1.1176
TEXT_SIZE = 5.2

body = s3d.cylinder("Coin", OUTER_DIAMETER, BODY_DEPTH)
engraving = s3d.extrude("500_Engraving", s3d.text("500", TEXT_SIZE), ENGRAVING_DEPTH)
engraving = s3d.at(engraving, z=BODY_DEPTH - ENGRAVING_DEPTH)
s3d.cut(body, engraving)