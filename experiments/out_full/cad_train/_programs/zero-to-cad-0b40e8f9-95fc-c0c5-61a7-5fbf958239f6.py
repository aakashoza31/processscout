import sand3d as s3d
import math

BODY_HEIGHT = 80.0
BODY_OUTER_RADIUS = 30.0
BOSS_RADIUS = 12.0
BOSS_HEIGHT = 20.0
WALL_THICKNESS = 5.0
CHAMFER_ANGLE_DEG = 20.0
CHAMFER_DISTANCE = WALL_THICKNESS * math.tan(math.radians(CHAMFER_ANGLE_DEG))

body = s3d.extrude("HalfBody", s3d.poly([s3d.arc(center=(BODY_OUTER_RADIUS / 2, 0), r=BODY_OUTER_RADIUS, start=90, end=270), (BODY_OUTER_RADIUS / 2, BODY_OUTER_RADIUS)]), BODY_HEIGHT)
s3d.hole(body, 2 * BOSS_RADIUS, depth=BOSS_HEIGHT, on=(BODY_OUTER_RADIUS / 2, 0, BODY_HEIGHT))
s3d.chamfer(body, CHAMFER_DISTANCE, edges="side")