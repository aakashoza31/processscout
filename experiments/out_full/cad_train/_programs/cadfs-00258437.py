import sand3d as s3d

OUTER_WIDTH = 10
INNER_WIDTH = OUTER_WIDTH / 2
EXTRUSION_LENGTH = 300

body = s3d.extrude("SquareTube", s3d.rect(OUTER_WIDTH, OUTER_WIDTH), EXTRUSION_LENGTH)
s3d.pocket(body, s3d.rect(INNER_WIDTH, INNER_WIDTH), depth=EXTRUSION_LENGTH, on=body.face("top"))