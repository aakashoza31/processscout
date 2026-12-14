import sand3d as s3d

WIDTH = 1507.07
HEIGHT = 1424.91
DEPTH = 285.75
WALL = 2.54

outer = s3d.box("ShelledPart", WIDTH, HEIGHT, DEPTH)
cavity = s3d.at(s3d.box("Cavity", WIDTH - 2 * WALL, HEIGHT - WALL, DEPTH), y=-WALL, z=WALL)
s3d.cut(outer, cavity)