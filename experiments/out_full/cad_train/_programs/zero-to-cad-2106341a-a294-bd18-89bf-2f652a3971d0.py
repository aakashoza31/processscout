import sand3d as s3d

BODY_DIAMETER = 80.0
BODY_LENGTH = 100.0
WALL_THICKNESS = 4.0
SINTERED_CAVITY_DIAMETER = 30.0
SINTERED_CAVITY_DEPTH = 20.0
SIDE_PORT_WIDTH = 20.0
SIDE_PORT_HEIGHT = 30.0
SIDE_PORT_DEPTH = WALL_THICKNESS + 2.0
FILLET_RADIUS = 2.0
SENSOR_HOLE_DIAMETER = 6.0
SENSOR_HOLE_OFFSET_Y = 5.0
SENSOR_HOLE_OFFSET_X = BODY_DIAMETER / 2 - WALL_THICKNESS / 2 - 5.0
CHAMFER_SIZE = 1.5
BOSS_DIAMETER = 20.0
BOSS_HEIGHT = 8.0
BOSS_HOLE_DIAMETER = 4.0
BOSS_HOLE_SPACING = 30.0

body = s3d.cylinder("body", BODY_DIAMETER, BODY_LENGTH)
s3d.chamfer(body, CHAMFER_SIZE, edges="bottom")
interior = s3d.at(s3d.cylinder("interior", BODY_DIAMETER - 2 * WALL_THICKNESS, BODY_LENGTH - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(body, interior)
s3d.hole(body, SINTERED_CAVITY_DIAMETER, depth=SINTERED_CAVITY_DEPTH, on=s3d.Frame((0, 0, BODY_LENGTH)))
s3d.hole(body, SENSOR_HOLE_DIAMETER, on=s3d.Frame((SENSOR_HOLE_OFFSET_X, SENSOR_HOLE_OFFSET_Y, BODY_LENGTH / 2), normal=(-1, 0, 0)))
port = s3d.extrude("side port tool", s3d.rect(SIDE_PORT_WIDTH, SIDE_PORT_HEIGHT, r=FILLET_RADIUS), SIDE_PORT_DEPTH)
port = s3d.at(port, on=s3d.Frame((BODY_DIAMETER / 2 - WALL_THICKNESS / 2, 0, BODY_LENGTH / 2), normal=(-1, 0, 0)))
s3d.cut(body, port)
bosses = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), on=s3d.grid(2, 1, BOSS_HOLE_SPACING))
bosses = s3d.at(bosses, z=BODY_LENGTH)
s3d.join(body, bosses)
bottom_bosses = s3d.at(s3d.cylinder("bottom boss", BOSS_DIAMETER, BOSS_HEIGHT), on=s3d.grid(2, 1, BOSS_HOLE_SPACING))
s3d.join(body, bottom_bosses)
s3d.hole(body, BOSS_HOLE_DIAMETER, on=s3d.grid(2, 1, BOSS_HOLE_SPACING).move(z=BODY_LENGTH + BOSS_HEIGHT))
s3d.hole(body, BOSS_HOLE_DIAMETER, on=s3d.grid(2, 1, BOSS_HOLE_SPACING).move(z=BOSS_HEIGHT))