import sand3d as s3d

SHORT_LENGTH = 600
LONG_LENGTH = 1400
WALL_HEIGHT = 600
WALL_THICKNESS = 30

long_wall = s3d.at(s3d.box("Long wall", LONG_LENGTH + WALL_THICKNESS, WALL_THICKNESS, WALL_HEIGHT), x=-(LONG_LENGTH + WALL_THICKNESS) / 2, y=-SHORT_LENGTH / 2)
short_wall = s3d.at(s3d.box("Short wall", WALL_THICKNESS, SHORT_LENGTH, WALL_HEIGHT), x=LONG_LENGTH / 2 - (LONG_LENGTH + WALL_THICKNESS) / 2, y=0)
s3d.join(long_wall, short_wall)