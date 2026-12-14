import sand3d as s3d
SHAFT_LENGTH = 55.0
HEAD_LENGTH = 15.0
SHAFT_OUTER_DIA = 12.0
SHAFT_INNER_DIA = 6.0
HEAD_OUTER_DIA = 15.0
CHAMFER = 1.0
KNURL_ROWS = 3
KNURL_COLS = 4
KNURL_SPACING = 3.0
KNURL_DIA = 2.0
KNURL_DEPTH = 1.0

shaft = s3d.tube("Shaft", SHAFT_OUTER_DIA, SHAFT_INNER_DIA, SHAFT_LENGTH)
head_body = s3d.cylinder("Head body", HEAD_OUTER_DIA, HEAD_LENGTH - CHAMFER)
head_taper = s3d.at(s3d.cone("Head chamfer", HEAD_OUTER_DIA, CHAMFER, d2=HEAD_OUTER_DIA - 2 * CHAMFER), z=HEAD_LENGTH - CHAMFER)
head = s3d.join(head_body, head_taper)
head = s3d.at(head, z=SHAFT_LENGTH)
s3d.join(shaft, head)
s3d.hole(shaft, KNURL_DIA, depth=KNURL_DEPTH, on=s3d.grid(KNURL_COLS, KNURL_ROWS, KNURL_SPACING).move(z=SHAFT_LENGTH + HEAD_LENGTH))