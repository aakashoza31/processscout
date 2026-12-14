import sand3d as s3d
LENGTH = 290.195 * 2
WIDTH = 125.095 * 2
HEIGHT = 190.5
WALL = 12.7

shell = s3d.extrude("Open shell", s3d.rect(LENGTH, WIDTH), HEIGHT)
cavity = s3d.at(s3d.extrude("Cavity", s3d.rect(LENGTH - 2 * WALL, WIDTH - 2 * WALL), HEIGHT - WALL + 1), z=WALL)
s3d.cut(shell, cavity)