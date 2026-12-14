import sand3d as s3d

WIDTH = 100
DEPTH = 80
HEIGHT = 50
WALL = 5

body = s3d.box("housing", WIDTH, DEPTH, HEIGHT)
opening = s3d.at(s3d.box("cavity_tool", WIDTH - 2 * WALL, DEPTH - WALL, HEIGHT - 2 * WALL), y=WALL / 2, z=WALL)
body = s3d.cut(body, opening)
