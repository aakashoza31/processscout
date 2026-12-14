import sand3d as s3d

OUTER_WIDTH = 139.9
OUTER_DEPTH = 75.0
WALL_THICKNESS = 5.0
WALL_HEIGHT = 65.5
BOTTOM_THICKNESS = 5.0
BOSS_RADIUS = 8.34
BOSS_HEIGHT = 7.5
BOSS_Z = 40.68

INNER_DEPTH = OUTER_DEPTH - 2.0 * WALL_THICKNESS
BODY_Y = BOSS_HEIGHT / 2.0
REAR_FACE_Y = BODY_Y - OUTER_DEPTH / 2.0

body = s3d.at(s3d.box("container", OUTER_WIDTH, OUTER_DEPTH, BOTTOM_THICKNESS), y=BODY_Y)
front = s3d.at(s3d.box("front wall", OUTER_WIDTH, WALL_THICKNESS, WALL_HEIGHT), y=BODY_Y + OUTER_DEPTH / 2.0 - WALL_THICKNESS / 2.0, z=0)
back = s3d.at(s3d.box("back wall", OUTER_WIDTH, WALL_THICKNESS, WALL_HEIGHT), y=BODY_Y - OUTER_DEPTH / 2.0 + WALL_THICKNESS / 2.0, z=0)
left = s3d.at(s3d.box("left wall", WALL_THICKNESS, INNER_DEPTH, WALL_HEIGHT), x=-OUTER_WIDTH / 2.0 + WALL_THICKNESS / 2.0, y=BODY_Y, z=0)
right = s3d.at(s3d.box("right wall", WALL_THICKNESS, INNER_DEPTH, WALL_HEIGHT), x=OUTER_WIDTH / 2.0 - WALL_THICKNESS / 2.0, y=BODY_Y, z=0)
s3d.join(body, front, back, left, right)
boss = s3d.cylinder("rear boss", 2.0 * BOSS_RADIUS, BOSS_HEIGHT)
boss = s3d.at(boss, y=REAR_FACE_Y, z=BOSS_Z, rx=90)
s3d.join(body, boss)