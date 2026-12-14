import sand3d as s3d
WIDTH = 65.0
HEIGHT = 30.0
DEPTH = 25.4
WALL = 2.54
body = s3d.box("ShelledRectangularBody", WIDTH, HEIGHT, DEPTH)
opening = s3d.box("cavity", WIDTH - WALL, HEIGHT - 2 * WALL, DEPTH - 2 * WALL)
opening = s3d.at(opening, x=WALL / 2, z=WALL)
s3d.cut(body, opening)