import sand3d as s3d

WIDTH = 70.0
DEPTH = 30.0
HEIGHT = 12.0
WALL = 4.0
RIB_WIDTH = 10.0
RIB_HEIGHT = 6.0
HOLE_DIA = 4.0
BLIND_DEPTH = 8.0
HOLE_OFFSET = 3.0
CHAMFER = 0.8

INNER_WIDTH = WIDTH - 2 * WALL
INNER_DEPTH = DEPTH - 2 * WALL

frame = s3d.box("Frame", WIDTH, DEPTH, HEIGHT)
s3d.pocket(frame, s3d.rect(INNER_WIDTH, INNER_DEPTH), depth=HEIGHT - WALL, on=frame.face("top"))
rib = s3d.at(s3d.box("Central rib", RIB_WIDTH, INNER_DEPTH, RIB_HEIGHT), z=HEIGHT / 2 - RIB_HEIGHT / 2)
s3d.join(frame, rib)
s3d.chamfer(frame, CHAMFER, edges="all")