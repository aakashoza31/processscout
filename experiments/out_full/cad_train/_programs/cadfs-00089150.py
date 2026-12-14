import sand3d as s3d

WIDTH = 151.76
HEIGHT = 151.59
DEPTH = 20.0
WALL = 1.524

panel = s3d.box("Panel", WIDTH, HEIGHT, DEPTH)
cavity = s3d.at(s3d.box("Cavity", WIDTH - 2 * WALL, HEIGHT - 2 * WALL, DEPTH - 2 * WALL), z=WALL)
s3d.cut(panel, cavity)