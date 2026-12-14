import sand3d as s3d

WIDTH = 14.6
HEIGHT = 26.0
DEPTH = 14.6
WALL = 2.5

outer = s3d.box("OuterSolid", WIDTH, DEPTH, HEIGHT)
inner = s3d.box("InnerCavity", WIDTH - 2 * WALL, DEPTH - 2 * WALL, HEIGHT - 2 * WALL)
s3d.at(inner, z=WALL)
s3d.cut(outer, inner)