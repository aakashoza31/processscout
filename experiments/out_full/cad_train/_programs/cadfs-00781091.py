import sand3d as s3d

WIDTH = 76.2
DEPTH = 25.4
WALL = 3.175
HALF_LENGTH = 355.6
CUT_DEPTH = 25.4

INNER_WIDTH = WIDTH - 2 * WALL
INNER_DEPTH = DEPTH - 2 * WALL
LENGTH = 2 * HALF_LENGTH

outer = s3d.at(s3d.box("tube", WIDTH, DEPTH, LENGTH), z=-HALF_LENGTH)
inner = s3d.at(s3d.box("core", INNER_WIDTH, INNER_DEPTH, LENGTH + 2 * WALL), z=-HALF_LENGTH - WALL)
tube = s3d.cut(outer, inner)
bottom_plane = s3d.Frame((0, -DEPTH, -HALF_LENGTH), normal=(0, -1, 1))
tube = s3d.split(tube, bottom_plane, keep="above")
top_plane = s3d.Frame((0, -DEPTH, HALF_LENGTH), normal=(0, 1, 1))
tube = s3d.split(tube, top_plane, keep="below")
tube = s3d.at(tube, z=HALF_LENGTH)
