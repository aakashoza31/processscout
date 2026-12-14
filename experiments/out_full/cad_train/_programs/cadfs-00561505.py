import sand3d as s3d

WIDTH = 320
HEIGHT = 320
DEPTH = 340
WALL_THICKNESS = 7
OPENING_WIDTH = 100
OPENING_HEIGHT = 40
OPENING_X = 110
OPENING_BOTTOM = 260

body = s3d.box("HollowBox", WIDTH, DEPTH, HEIGHT)
inner_width = WIDTH - 2 * WALL_THICKNESS
inner_depth = DEPTH - 2 * WALL_THICKNESS
inner_height = HEIGHT - WALL_THICKNESS
interior = s3d.at(s3d.box("Interior", inner_width, inner_depth, inner_height + WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(body, interior)
opening = s3d.at(s3d.box("FrontOpening", OPENING_WIDTH, WALL_THICKNESS * 2, OPENING_HEIGHT), x=OPENING_X + OPENING_WIDTH / 2 - WIDTH / 2, y=-DEPTH / 2 + WALL_THICKNESS / 2, z=OPENING_BOTTOM + OPENING_HEIGHT / 2)
s3d.cut(body, opening)
s3d.at(body, x=0, y=0, z=0)
