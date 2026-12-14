import sand3d as s3d

WIDTH = 80.0
DEPTH = 40.0
HEIGHT = 6.0
WALL_THICKNESS = 4.0
CHAMFER = 1.0

part = s3d.extrude("Part", s3d.rect(WIDTH, DEPTH, chamfer=CHAMFER), HEIGHT)
cavity = s3d.at(s3d.box("Cavity", WIDTH - 2 * WALL_THICKNESS, DEPTH - 2 * WALL_THICKNESS, HEIGHT + 2), z=-1)
s3d.cut(part, cavity)