import sand3d as s3d
import math
CLAMP_RADIUS = 40.0
CLAMP_THICKNESS = 8.0
CLAMP_BASE_HEIGHT = 6.0
BOSS_RADIUS = 8.0
SCREW_HOLE_DIAMETER = 4.0
SCREW_HEAD_DIAMETER = 10.0
CHAMFER_DISTANCE = 1.0
MOUNTING_HOLE_DIAMETER = 5.0
MOUNTING_HOLE_OFFSET_X = 20.0
MOUNTING_HOLE_OFFSET_Y = 2.0
profile_area = 2 * CLAMP_RADIUS * CLAMP_BASE_HEIGHT + math.pi * CLAMP_RADIUS**2 / 2
centroid_y = ((2 * CLAMP_RADIUS * CLAMP_BASE_HEIGHT) * (CLAMP_BASE_HEIGHT / 2) + (math.pi * CLAMP_RADIUS**2 / 2) * (CLAMP_BASE_HEIGHT + 4 * CLAMP_RADIUS / (3 * math.pi))) / profile_area
base = s3d.extrude("Clamp", s3d.poly([(-CLAMP_RADIUS, 0), (-CLAMP_RADIUS, CLAMP_BASE_HEIGHT), s3d.arc(center=(0, CLAMP_BASE_HEIGHT), r=CLAMP_RADIUS, start=180, end=0), (CLAMP_RADIUS, 0)]), CLAMP_THICKNESS)
boss = s3d.at(s3d.cylinder("Boss", 2 * BOSS_RADIUS, CLAMP_THICKNESS), y=centroid_y, z=CLAMP_THICKNESS)
s3d.chamfer(boss, CHAMFER_DISTANCE, edges="top")
s3d.join(base, boss)
s3d.hole(base, SCREW_HOLE_DIAMETER, on=[s3d.Frame((0, centroid_y, 0))])
s3d.hole(base, MOUNTING_HOLE_DIAMETER, on=[s3d.Frame((-MOUNTING_HOLE_OFFSET_X, centroid_y + MOUNTING_HOLE_OFFSET_Y, 0)), s3d.Frame((MOUNTING_HOLE_OFFSET_X, centroid_y + MOUNTING_HOLE_OFFSET_Y, 0))])