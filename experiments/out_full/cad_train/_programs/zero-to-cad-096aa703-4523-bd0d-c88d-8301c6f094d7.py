import sand3d as s3d
import math

BODY_RADIUS = 30
BODY_LENGTH = 60
WALL_THICKNESS = 5
GROOVE_WIDTH = 8
GROOVE_DEPTH = 1.5
FILLET_RADIUS = 1.2
CHAMFER_SIZE = 0.7
PORT_RADIUS = 8
PORT_LENGTH = 20
BOSS_RADIUS = 8
BOSS_HEIGHT = 20

body = s3d.cylinder("Body", 2 * BODY_RADIUS, BODY_LENGTH)
s3d.fillet(body, FILLET_RADIUS, edges="top bottom")
cavity = s3d.at(s3d.cylinder("cavity", 2 * (BODY_RADIUS - WALL_THICKNESS), BODY_LENGTH - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(body, cavity)
port = s3d.at(s3d.cylinder("port cutter", 2 * PORT_RADIUS, PORT_LENGTH + WALL_THICKNESS), x=(PORT_LENGTH + WALL_THICKNESS) / 2, y=BODY_RADIUS - WALL_THICKNESS / 2, z=BODY_LENGTH / 2, ry=90)
s3d.cut(body, port)
boss_offset = BODY_RADIUS - WALL_THICKNESS - BOSS_RADIUS / 2
boss = s3d.at(s3d.cylinder("boss", 2 * BOSS_RADIUS, 2 * BOSS_HEIGHT), x=boss_offset, z=BODY_LENGTH / 2 - BOSS_HEIGHT)
s3d.join(body, boss)