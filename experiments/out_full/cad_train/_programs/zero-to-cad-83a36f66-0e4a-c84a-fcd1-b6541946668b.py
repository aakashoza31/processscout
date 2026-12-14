import sand3d as s3d
import math

INNER_RADIUS = 20
OUTER_RADIUS_BOTTOM = 45
OUTER_RADIUS_TOP = 48
HEIGHT = 15
FILLET_RADIUS = 2
HOLE_DIAMETER = 5
NUM_HOLES = 6
BOSS_RADIUS = 10
BOSS_HEIGHT = 5
VENT_WIDTH = 8
VENT_HEIGHT = 2
VENT_DEPTH = 4
VENT_COUNT = 8
VENT_START_ANGLE = 15

MID_RADIUS = (INNER_RADIUS + OUTER_RADIUS_BOTTOM) / 2
OUTER_TAPER = -math.degrees(math.atan((OUTER_RADIUS_TOP - OUTER_RADIUS_BOTTOM) / HEIGHT))

base = s3d.extrude("base", s3d.circle(2 * OUTER_RADIUS_BOTTOM), HEIGHT, taper=OUTER_TAPER)
s3d.hole(base, 2 * INNER_RADIUS, depth=HEIGHT + 2 * FILLET_RADIUS)
s3d.chamfer(base, FILLET_RADIUS, edges="all")
s3d.hole(base, HOLE_DIAMETER, on=s3d.ring(NUM_HOLES, MID_RADIUS))
boss = s3d.cylinder("boss", 2 * BOSS_RADIUS, HEIGHT + BOSS_HEIGHT)
base = s3d.join(base, boss)
vent = s3d.at(s3d.box("vent", VENT_WIDTH, VENT_HEIGHT, VENT_DEPTH + FILLET_RADIUS), z=HEIGHT - (VENT_DEPTH + FILLET_RADIUS) / 2)
vents = s3d.at(vent, on=s3d.ring(VENT_COUNT, MID_RADIUS, start=VENT_START_ANGLE))
s3d.cut(base, vents)