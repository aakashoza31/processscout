import sand3d as s3d
WIDTH = 560
HEIGHT = 720
DEPTH = 600
WALL = 18
LEDGE_WIDTH = 43.09 - 26.35
LEDGE_HEIGHT = 94.99 - 18
LEDGE_DEPTH = 562
body = s3d.box("Enclosure", WIDTH, DEPTH, HEIGHT)
cavity = s3d.box("Cavity", WIDTH - 2 * WALL, DEPTH - WALL, HEIGHT - WALL)
cavity = s3d.at(cavity, y=-DEPTH / 2 + (DEPTH - WALL) / 2, z=WALL + (HEIGHT - WALL) / 2)
s3d.cut(body, cavity)
ledge = s3d.box("Interior ledge", LEDGE_WIDTH, LEDGE_DEPTH, LEDGE_HEIGHT)
ledge = s3d.at(ledge, y=-DEPTH / 2 + WALL + LEDGE_DEPTH / 2, z=WALL + LEDGE_HEIGHT / 2)
s3d.join(body, ledge)