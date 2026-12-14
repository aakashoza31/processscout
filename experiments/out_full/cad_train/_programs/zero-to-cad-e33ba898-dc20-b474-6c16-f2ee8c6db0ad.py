import sand3d as s3d
import math

CHUTE_HEIGHT = 70.0
OUTER_RADIUS = 30.0
WALL_THICKNESS = 4.0
INNER_FILLET = 3.0
CLEARANCE_HOLE_DIAMETER = 6.0

HEIGHT = CHUTE_HEIGHT / 2
INNER_RADIUS = OUTER_RADIUS - WALL_THICKNESS
CENTER = (-OUTER_RADIUS / 2, -OUTER_RADIUS / 2)
ANGLE = 45.0
HOLE_RADIUS = OUTER_RADIUS - WALL_THICKNESS / 2

profile = s3d.poly([
    (CENTER[0] + OUTER_RADIUS, CENTER[1]),
    s3d.arc(center=CENTER, r=OUTER_RADIUS, start=0, end=90),
    (CENTER[0], CENTER[1] + INNER_RADIUS),
    s3d.arc(center=CENTER, r=INNER_RADIUS, start=90, end=0),
])
chute = s3d.extrude("QuarterPipe", profile, HEIGHT)
hole_frame = s3d.Frame((HOLE_RADIUS * math.cos(math.radians(ANGLE)), HOLE_RADIUS * math.sin(math.radians(ANGLE)), HEIGHT / 2), normal=(math.cos(math.radians(ANGLE)), math.sin(math.radians(ANGLE)), 0), up=(0, 0, 1))
s3d.hole(chute, CLEARANCE_HOLE_DIAMETER, depth=WALL_THICKNESS + CLEARANCE_HOLE_DIAMETER, on=hole_frame)
