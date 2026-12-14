import sand3d as s3d
WIDTH = 197.05
HEIGHT = 143.71
BODY_DEPTH = 152.4
CORNER_RADIUS = 9.525
GROOVE_DEPTH = 25.4
GROOVE_WIDTH = 2.667
body = s3d.extrude("Enclosure", s3d.rect(WIDTH, HEIGHT, r=CORNER_RADIUS), BODY_DEPTH)
outer = s3d.extrude("Groove outer", s3d.rect(WIDTH, HEIGHT, r=CORNER_RADIUS), GROOVE_DEPTH)
inner = s3d.extrude("Groove inner", s3d.rect(WIDTH - 2 * GROOVE_WIDTH, HEIGHT - 2 * GROOVE_WIDTH, r=CORNER_RADIUS - GROOVE_WIDTH), GROOVE_DEPTH)
groove = s3d.cut(outer, inner)
groove = s3d.at(groove, z=BODY_DEPTH - GROOVE_DEPTH)
body = s3d.cut(body, groove)