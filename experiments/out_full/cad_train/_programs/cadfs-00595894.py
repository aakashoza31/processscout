import sand3d as s3d

HALF_WIDTH = 600
HALF_DEPTH = 345
LEG_WIDTH = 25
LEG_DEPTH = 25
TOP_THICKNESS = 20
LEG_LENGTH = 790

table = s3d.at(s3d.box("Tabletop", 2 * HALF_WIDTH, 2 * HALF_DEPTH, TOP_THICKNESS), z=LEG_LENGTH)
legs = s3d.at(s3d.box("Leg", LEG_WIDTH, LEG_DEPTH, LEG_LENGTH + TOP_THICKNESS), on=s3d.grid(2, 2, 2 * (HALF_WIDTH - LEG_WIDTH / 2), 2 * (HALF_DEPTH - LEG_DEPTH / 2)))
s3d.join(table, legs)