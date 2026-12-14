import sand3d as s3d

WIDTH = 20
HEIGHT = 40
WALL = 2
LENGTH = 110
OFFSET = 25.4

tube = s3d.extrude("RectangularTube", s3d.rect(HEIGHT, WIDTH), LENGTH)
s3d.pocket(tube, s3d.rect(HEIGHT - 2 * WALL, WIDTH - 2 * WALL), depth=LENGTH)
tube = s3d.at(tube, x=-LENGTH / 2, z=HEIGHT / 2, ry=90)