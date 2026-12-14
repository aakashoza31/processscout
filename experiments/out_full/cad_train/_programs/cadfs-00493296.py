import sand3d as s3d
WALL_WIDTH = 300
WALL_DEPTH = 300
WALL_HEIGHT = 200
ROOF_SPAN = 320
ROOF_RIDGE_HEIGHT = 360
WINDOW_WIDTH = 50
WINDOW_HEIGHT = 75
WINDOW_DEPTH = 25
WINDOW_BOTTOM = 115
DOOR_WIDTH = 50
DOOR_HEIGHT = 75
DOOR_BOTTOM = 10
DOOR_DEPTH = 2
wall = s3d.box("House", WALL_WIDTH, WALL_DEPTH, WALL_HEIGHT)
roof = s3d.extrude("Roof", s3d.poly([(-ROOF_SPAN / 2, 0), (ROOF_SPAN / 2, 0), (0, ROOF_RIDGE_HEIGHT - WALL_HEIGHT)]), WALL_WIDTH, on=s3d.Frame((-WALL_WIDTH / 2, 0, WALL_HEIGHT), normal=(1, 0, 0), up=(0, 0, 1)))
s3d.join(wall, roof)
s3d.pocket(wall, s3d.rect(WINDOW_WIDTH, WINDOW_HEIGHT), depth=WINDOW_DEPTH, on=s3d.grid(3, 1, 101.5).move(y=-WALL_DEPTH / 2).move(z=WINDOW_BOTTOM + WINDOW_HEIGHT / 2))
s3d.pocket(wall, s3d.rect(DOOR_WIDTH, DOOR_HEIGHT), depth=DOOR_DEPTH, on=s3d.Frame((0, -WALL_DEPTH / 2, DOOR_BOTTOM + DOOR_HEIGHT / 2), normal=(0, -1, 0), up=(0, 0, 1)))