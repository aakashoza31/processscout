import sand3d as s3d
import math

INNER_RADIUS = 15.0
OUTER_RADIUS = 30.0
ARC_HEIGHT = 20.0
BASE_HEIGHT = 45.0
BOSS_RADIUS = 10.0
BOSS_HEIGHT = 15.0
CHAMFER = 1.0
THREAD_DIAMETER = 5.0
THREAD_DEPTH = 12.0

arc_center_x = INNER_RADIUS + (OUTER_RADIUS - INNER_RADIUS) / 4
arc_center_z = ARC_HEIGHT + (OUTER_RADIUS - INNER_RADIUS) / 24
arc_radius = math.hypot((OUTER_RADIUS - INNER_RADIUS) / 4, ARC_HEIGHT / 2 + (OUTER_RADIUS - INNER_RADIUS) / 24)
arc_start = math.degrees(math.atan2(-arc_radius * (ARC_HEIGHT / 2 + (OUTER_RADIUS - INNER_RADIUS) / 24) / arc_radius, -((OUTER_RADIUS - INNER_RADIUS) / 4)))
arc_end = math.degrees(math.atan2(ARC_HEIGHT - arc_center_z, OUTER_RADIUS - arc_center_x))

solid = s3d.revolve("RevolvedSolid", [
    (0, 0),
    (INNER_RADIUS - CHAMFER, 0),
    (INNER_RADIUS, CHAMFER),
    (INNER_RADIUS, ARC_HEIGHT / 2),
    s3d.arc(center=(arc_center_x, arc_center_z), r=arc_radius, start=arc_start, end=arc_end),
    (OUTER_RADIUS, BASE_HEIGHT - BOSS_HEIGHT),
    (BOSS_RADIUS, BASE_HEIGHT - BOSS_HEIGHT),
    (BOSS_RADIUS, BASE_HEIGHT),
    (0, BASE_HEIGHT),
])