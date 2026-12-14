import sand3d as s3d
LENGTH = 1400
WIDTH = 700
TOP_THICKNESS = 25
INSET = 30
APRON_DEPTH = 37
LEG_LENGTH = 690
LEG_WIDTH = INSET
EPSILON = 0.01

table = s3d.at(s3d.box("table", LENGTH, WIDTH, TOP_THICKNESS), z=LEG_LENGTH + APRON_DEPTH)
apron = s3d.at(s3d.box("apron outer", LENGTH, WIDTH, APRON_DEPTH + EPSILON), z=LEG_LENGTH)
opening = s3d.at(s3d.box("apron opening", LENGTH - 2 * INSET, WIDTH - 2 * INSET, APRON_DEPTH + 2 * EPSILON), z=LEG_LENGTH)
apron = s3d.cut(apron, opening)
table = s3d.join(table, apron)
legs = s3d.at(s3d.box("leg", LEG_WIDTH, LEG_WIDTH, LEG_LENGTH + EPSILON), on=s3d.grid(2, 2, LENGTH - 2 * INSET - LEG_WIDTH, WIDTH - 2 * INSET - LEG_WIDTH))
table = s3d.join(table, legs)
