import sand3d as s3d
CHUTE_LENGTH = 100.0
CHUTE_WIDTH = 40.0
CHUTE_HEIGHT = 30.0
WALL_THICKNESS = 4.0

inner_length = CHUTE_LENGTH - 2 * WALL_THICKNESS
inner_height = CHUTE_HEIGHT - 2 * WALL_THICKNESS
inner_width = CHUTE_WIDTH - WALL_THICKNESS

base = s3d.box("base", CHUTE_LENGTH, CHUTE_HEIGHT, CHUTE_WIDTH)
inner = s3d.at(s3d.box("inner", inner_length, inner_height, inner_width), x=-CHUTE_LENGTH / 2, y=-CHUTE_HEIGHT / 2, z=WALL_THICKNESS)
s3d.cut(base, inner)