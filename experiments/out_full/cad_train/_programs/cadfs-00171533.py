import sand3d as s3d

OUTER_WIDTH = 50
INNER_WIDTH = 45
FLANGE_DEPTH = 5
BODY_DEPTH = 20

flange = s3d.extrude("flange", s3d.rect(OUTER_WIDTH, OUTER_WIDTH), FLANGE_DEPTH, on=s3d.Frame((0, 0, OUTER_WIDTH / 2), normal=(1, 0, 0), up=(0, 0, 1)))
body = s3d.extrude("body", s3d.rect(INNER_WIDTH, INNER_WIDTH), BODY_DEPTH, on=s3d.Frame((FLANGE_DEPTH, 0, OUTER_WIDTH / 2), normal=(1, 0, 0), up=(0, 0, 1)))
s3d.join(flange, body)