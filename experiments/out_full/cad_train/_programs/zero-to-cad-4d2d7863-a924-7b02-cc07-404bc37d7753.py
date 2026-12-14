import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_DEPTH = 60.0
PLATE_HEIGHT = 5.0
FILLET_RADIUS = 2.0
SOCKET_WIDTH = 30.0
SOCKET_DEPTH = 20.0
SOCKET_HEIGHT = 4.0
SOCKET_CHAMFER = 0.8
SOCKET_OFFSET = 5.0
BOSS_RADIUS = 12.0
BOSS_HEIGHT = 6.0
HOLE_DIAMETER = 5.0
HOLE_PITCH_X = 20.0
HOLE_PITCH_Y = 20.0
HOLE_COLS = 3
HOLE_ROWS = 2

plate = s3d.extrude("MotorMount", s3d.rect(PLATE_WIDTH, PLATE_DEPTH, r=FILLET_RADIUS), PLATE_HEIGHT)
plate = s3d.at(plate, x=-6, y=-6)
boss = s3d.at(s3d.cylinder("boss", 2 * BOSS_RADIUS, BOSS_HEIGHT), x=34, y=24)
s3d.join(plate, boss)
socket = s3d.extrude("socket_tool", s3d.rect(SOCKET_WIDTH, SOCKET_DEPTH), SOCKET_HEIGHT, taper=SOCKET_CHAMFER / SOCKET_HEIGHT)
socket = s3d.at(socket, x=-6, y=-1)
s3d.cut(plate, socket)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(HOLE_COLS, HOLE_ROWS, HOLE_PITCH_X, HOLE_PITCH_Y).move(x=-6, y=-6), depth=max(PLATE_HEIGHT, BOSS_HEIGHT) + 2.0)