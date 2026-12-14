import sand3d as s3d

SQUARE_SIDE = 127.0
POSITIVE_DEPTH = 53.848
NEGATIVE_DEPTH = 25.4
DRAFT_ANGLE = 3.0

upper = s3d.extrude("DraftedExtrusion", s3d.rect(SQUARE_SIDE, SQUARE_SIDE), POSITIVE_DEPTH, taper=DRAFT_ANGLE)
lower = s3d.transform(s3d.extrude("lower", s3d.rect(SQUARE_SIDE, SQUARE_SIDE), NEGATIVE_DEPTH, taper=DRAFT_ANGLE), rx=180)
body = s3d.join(upper, lower)
body = s3d.at(body, z=NEGATIVE_DEPTH, anchor="bottom")