import sand3d as s3d

SIDE = 101.6
WALL = 2.54
DEPTH = 50.8
OFFSET = 25.4
INNER_SIDE = SIDE - 2 * WALL
CUTTER_DEPTH = DEPTH + 2 * WALL

outer = s3d.box("Hollow square shell", SIDE, SIDE, DEPTH)
cutter = s3d.at(s3d.box("Through cavity", INNER_SIDE, INNER_SIDE, CUTTER_DEPTH), z=-WALL)
s3d.cut(outer, cutter)