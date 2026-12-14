import sand3d as s3d

WIDTH = 4200
DEPTH = 6900
HEIGHT = 2800
WALL = 100
OPENING_WIDTH = 900
OPENING_HEIGHT = 1200
OPENING_Y_CENTER = 1900
OPENING_Z_BOTTOM = 900

base = s3d.box("Base", WIDTH, DEPTH, WALL)
back_wall = s3d.at(s3d.box("Back wall", WIDTH, WALL, HEIGHT), y=DEPTH / 2 - WALL / 2, z=WALL)
right_wall = s3d.at(s3d.box("Right wall", WALL, DEPTH, HEIGHT), x=WIDTH / 2 - WALL / 2, z=WALL)
shell = s3d.join(base, back_wall, right_wall)
opening = s3d.at(s3d.box("Opening tool", WALL * 2, OPENING_WIDTH, OPENING_HEIGHT), x=WIDTH / 2 - WALL / 2, y=OPENING_Y_CENTER, z=OPENING_Z_BOTTOM)
s3d.cut(shell, opening)