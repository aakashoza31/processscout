import sand3d as s3d

WIDTH = 500.0
HEIGHT = 180.0
LENGTH = 250.0
WALL = 10.0
POCKET_DEPTH = 25.0
POCKET_RADIUS = 76.5
CENTER_X = 16.63
CENTER_Y = -3.74
POCKET_SPACING = 266.5

body = s3d.box("Hollow rectangular shell", WIDTH, HEIGHT, LENGTH)
cavity = s3d.box("Cavity", WIDTH - 2 * WALL, HEIGHT - 2 * WALL, LENGTH - WALL + 1)
cavity = s3d.at(cavity, x=0, y=0, z=0)
s3d.cut(body, cavity)
pockets = s3d.cylinder("Pocket cutters", 2 * POCKET_RADIUS, POCKET_DEPTH + 2)
pockets = s3d.at(pockets, z=LENGTH - POCKET_DEPTH - 1)
s3d.cut(body, s3d.at(s3d.copy(pockets), x=-POCKET_SPACING / 2), s3d.at(pockets, x=POCKET_SPACING / 2))