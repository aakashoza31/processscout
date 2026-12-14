import sand3d as s3d

INNER_WIDTH = 68.6
FIRST_OFFSET = 2.0
SECOND_OFFSET_X = 7.45
SECOND_OFFSET_Y = 3.325
BOTTOM_HEIGHT = 3.0
FIRST_WALL_HEIGHT = 23.5
SECOND_WALL_HEIGHT = 43.3

inner = s3d.rect(INNER_WIDTH, INNER_WIDTH)
first_outer = s3d.rect(INNER_WIDTH + 2 * FIRST_OFFSET, INNER_WIDTH + 2 * FIRST_OFFSET)
second_outer = s3d.rect(INNER_WIDTH + 2 * SECOND_OFFSET_X, INNER_WIDTH + 2 * SECOND_OFFSET_Y)
first_wall = s3d.extrude("First wall", first_outer, FIRST_WALL_HEIGHT)
s3d.extrude("First opening cutter", inner, FIRST_WALL_HEIGHT).transform if False else None
first_wall = s3d.cut(first_wall, s3d.at(s3d.extrude("First opening", inner, FIRST_WALL_HEIGHT + 2), z=-1))
base = s3d.extrude("Bottom", inner, BOTTOM_HEIGHT)
s3d.join(base, first_wall)
second_wall = s3d.extrude("Outer wall", second_outer, SECOND_WALL_HEIGHT)
second_wall = s3d.cut(second_wall, s3d.at(s3d.extrude("Outer opening", first_outer, SECOND_WALL_HEIGHT + 2), z=-1))
s3d.join(base, second_wall)
s3d.transform(base, x=SECOND_OFFSET_X / 2, y=(SECOND_OFFSET_Y - SECOND_OFFSET_X) / 2)