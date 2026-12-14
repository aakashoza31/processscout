import sand3d as s3d

SIDE = 50.0
HEIGHT = 50.0
WALL = 2.5
BORE_RADIUS = 18.7425
INNER_RADIUS = BORE_RADIUS - WALL
BOTTOM = s3d.box("bottom", SIDE, SIDE, WALL)
s3d.hole(BOTTOM, INNER_RADIUS * 2)
BACK = s3d.at(s3d.box("back_wall", SIDE, WALL, HEIGHT - WALL), y=SIDE / 2 - WALL / 2, z=WALL)
LEFT = s3d.at(s3d.box("left_wall", WALL, SIDE - 2 * WALL, HEIGHT - WALL), x=-SIDE / 2 + WALL / 2, z=WALL)
RIGHT = s3d.at(s3d.box("right_wall", WALL, SIDE - 2 * WALL, HEIGHT - WALL), x=SIDE / 2 - WALL / 2, z=WALL)
TUBE = s3d.at(s3d.tube("tube", BORE_RADIUS * 2, INNER_RADIUS * 2, HEIGHT + WALL), z=WALL)
s3d.join(BOTTOM, BACK, LEFT, RIGHT, TUBE)