import sand3d as s3d
OUTER_WIDTH = 60
OUTER_HEIGHT = 60
LENGTH = 80
WALL = 3
outer = s3d.box("HollowBox", OUTER_WIDTH, LENGTH, OUTER_HEIGHT)
inner = s3d.at(s3d.box("cavity", OUTER_WIDTH + 2 * WALL, LENGTH - 2 * WALL, OUTER_HEIGHT - 2 * WALL), z=WALL)
s3d.cut(outer, inner)