import sand3d as s3d

WIDTH = 40
DEPTH = 40
HEIGHT = 80
WALL = 2.5

outer = s3d.extrude("outer", s3d.rect(WIDTH, DEPTH), HEIGHT)
inner = s3d.at(s3d.extrude("inner", s3d.rect(WIDTH - 2 * WALL, DEPTH - 2 * WALL), HEIGHT - WALL), z=WALL)
tube = s3d.cut(outer, inner)
