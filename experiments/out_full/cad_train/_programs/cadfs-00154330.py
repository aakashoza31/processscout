import sand3d as s3d

OUTER_WIDTH = 20
INNER_WIDTH = 16
WALL_HEIGHT = 9.5
FLOOR_THICKNESS = 2

cup = s3d.box("Square cup", OUTER_WIDTH, OUTER_WIDTH, WALL_HEIGHT)
s3d.pocket(cup, s3d.rect(INNER_WIDTH, INNER_WIDTH), depth=WALL_HEIGHT - FLOOR_THICKNESS, on=cup.face("top"))