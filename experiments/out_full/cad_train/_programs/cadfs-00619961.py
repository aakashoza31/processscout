import sand3d as s3d
import math

BODY_RADIUS = 15.5
BODY_LENGTH = 57.0
BODY_START = -25.0
BOSS_RADIUS = 6.0
BOSS_DEPTH = 3.5
PIN_RADIUS = 1.5
PIN_LENGTH = 15.5
HOLE_DIAMETER = 2.5
HOLE_OFFSET = 11.0 / math.sqrt(2.0)
HOLE_COUNT = 4
HOLE_MARGIN = 1.0

body = s3d.at(s3d.cylinder("Body", 2 * BODY_RADIUS, BODY_LENGTH), z=PIN_LENGTH + BOSS_DEPTH)
boss = s3d.at(s3d.cylinder("Boss", 2 * BOSS_RADIUS, BOSS_DEPTH), z=PIN_LENGTH)
pin = s3d.cylinder("Pin", 2 * PIN_RADIUS, PIN_LENGTH)
s3d.join(body, boss, pin)
s3d.hole(body, HOLE_DIAMETER, depth=BODY_LENGTH + 2 * HOLE_MARGIN, on=s3d.ring(HOLE_COUNT, HOLE_OFFSET).move(z=PIN_LENGTH + BOSS_DEPTH + BODY_LENGTH / 2))