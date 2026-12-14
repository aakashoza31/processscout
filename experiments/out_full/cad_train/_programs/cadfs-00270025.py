import sand3d as s3d

WIDTH = 247.7
HEIGHT = 95.85
DEPTH = 91.35
WALL = 2.54

outer = s3d.extrude("ShelledRectangularSolid", s3d.rect(WIDTH, HEIGHT), DEPTH)
inner = s3d.at(s3d.extrude("inner void", s3d.rect(WIDTH - 2 * WALL, HEIGHT - 2 * WALL), DEPTH - WALL), z=WALL)
s3d.cut(outer, inner)
s3d.at(outer, z=0)