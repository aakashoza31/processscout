import sand3d as s3d

X_LEFT = -48.37
X_RIGHT = 43.97
Y_BOTTOM = -38.29
Y_TOP = 59.14
DEPTH = 25.4
WALL = 2.54

WIDTH = X_RIGHT - X_LEFT
HEIGHT = Y_TOP - Y_BOTTOM
INNER_WIDTH = WIDTH - 2 * WALL
INNER_HEIGHT = HEIGHT - 2 * WALL

body = s3d.box("ShelledRectangle", WIDTH, HEIGHT, DEPTH)
cavity = s3d.at(s3d.extrude("interior", s3d.rect(INNER_WIDTH, INNER_HEIGHT), DEPTH - WALL), z=WALL)
s3d.cut(body, cavity)