import sand3d as s3d
import math

END_RADIUS = 76.2
SIDE_RADIUS = 139.7
NECK_X = 28.575
SIDE_X = 115.8875
NECK_Y = 70.64
SIDE_Y = 35.32
PLATE_THICKNESS = 12.7
HOLE_RADIUS = 12.7
HOLE_OFFSET = 101.6
BOSS_RADIUS = 50.8
BOSS_HEIGHT = 76.2
BORE_RADIUS = 38.1

neck_angle = math.degrees(math.atan2(NECK_Y, NECK_X))
side_angle = math.degrees(math.atan2(SIDE_Y, SIDE_X))
profile = s3d.poly([
    s3d.arc(center=(0, 0), r=END_RADIUS, start=180+neck_angle, end=360-neck_angle),
    (SIDE_X, -SIDE_Y),
    s3d.arc(center=(0, 0), r=SIDE_RADIUS, start=-side_angle, end=side_angle),
    (NECK_X, NECK_Y),
    s3d.arc(center=(0, 0), r=END_RADIUS, start=neck_angle, end=180-neck_angle),
    (-SIDE_X, SIDE_Y),
    s3d.arc(center=(0, 0), r=SIDE_RADIUS, start=180-side_angle, end=180+side_angle),
])
plate = s3d.extrude("Plate", profile, PLATE_THICKNESS)
s3d.hole(plate, 2 * HOLE_RADIUS, on=s3d.grid(2, 1, 2 * HOLE_OFFSET))
boss = s3d.at(s3d.cylinder("Boss", 2 * BOSS_RADIUS, BOSS_HEIGHT), z=PLATE_THICKNESS)
s3d.hole(boss, 2 * BORE_RADIUS, on=boss.face("top"), depth=BOSS_HEIGHT)