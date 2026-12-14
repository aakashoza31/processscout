import sand3d as s3d

OUTER_WIDTH = 31.75
WALL_THICKNESS = 3.175
TUBE_LENGTH = 50.8

outer = s3d.extrude("SquareTube", s3d.rect(OUTER_WIDTH, OUTER_WIDTH), TUBE_LENGTH)
inner_width = OUTER_WIDTH - 2 * WALL_THICKNESS
inner = s3d.extrude("Opening", s3d.rect(inner_width, inner_width), TUBE_LENGTH)
s3d.cut(outer, inner)
s3d.transform(outer, y=TUBE_LENGTH / 2, z=OUTER_WIDTH / 2, rx=90)