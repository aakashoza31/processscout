import sand3d as s3d

LENGTH = 609.6
OUTER_WIDTH = 76.2
OUTER_HEIGHT = 50.8
OUTER_CORNER_RADIUS = 6.35
WALL = 3.175
INNER_WIDTH = OUTER_WIDTH - 2 * WALL
INNER_HEIGHT = OUTER_HEIGHT - 2 * WALL
INNER_CORNER_RADIUS = OUTER_CORNER_RADIUS - WALL

section = s3d.Frame((0, 0, 0), normal=(1, 0, 0), up=(0, 0, 1))
outer = s3d.extrude("outer", s3d.rect(OUTER_WIDTH, OUTER_HEIGHT, r=OUTER_CORNER_RADIUS), LENGTH, on=section)
inner = s3d.extrude("inner", s3d.rect(INNER_WIDTH, INNER_HEIGHT, r=INNER_CORNER_RADIUS), LENGTH + 2 * WALL, on=section.offset(-WALL))
s3d.cut(outer, inner)
s3d.at(outer, z=OUTER_HEIGHT / 2)