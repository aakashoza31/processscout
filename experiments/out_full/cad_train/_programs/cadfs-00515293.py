import sand3d as s3d
OUTER_HALF_WIDTH = 1425
OUTER_HALF_DEPTH = 1790
WALL_THICKNESS = 20
BASE_Z = 25
BASE_THICKNESS = 10
WALL_HEIGHT = 2500
OUTER_WIDTH = 2 * OUTER_HALF_WIDTH
OUTER_DEPTH = 2 * OUTER_HALF_DEPTH
INNER_HALF_WIDTH = OUTER_HALF_WIDTH - WALL_THICKNESS
INNER_HALF_DEPTH = OUTER_HALF_DEPTH - WALL_THICKNESS

part = s3d.box("Part", OUTER_WIDTH, OUTER_DEPTH, WALL_HEIGHT)
s3d.at(part, z=BASE_Z)
cavity = s3d.box("Interior", 2 * INNER_HALF_WIDTH, 2 * INNER_HALF_DEPTH, WALL_HEIGHT - BASE_THICKNESS)
s3d.at(cavity, z=BASE_Z + BASE_THICKNESS)
s3d.cut(part, cavity)
opening_1 = s3d.box("Opening1", 1295 - (-525), WALL_THICKNESS + 2, 2010 - 10)
s3d.at(opening_1, x=(-1295 + -525) / 2, y=OUTER_HALF_DEPTH, z=(10 + 2010) / 2)
s3d.cut(part, opening_1)
opening_2 = s3d.box("Opening2", 795 - (-425), WALL_THICKNESS + 2, 2320 - 910)
s3d.at(opening_2, x=(-425 + 795) / 2, y=-OUTER_HALF_DEPTH, z=(910 + 2320) / 2)
s3d.cut(part, opening_2)
opening_3 = s3d.box("Opening3", 445 - (-815), WALL_THICKNESS + 2, 910 - 880)
s3d.at(opening_3, x=(-815 + 445) / 2, y=OUTER_HALF_DEPTH, z=(880 + 910) / 2)
s3d.cut(part, opening_3)