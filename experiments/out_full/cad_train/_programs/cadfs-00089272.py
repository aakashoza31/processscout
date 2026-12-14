import sand3d as s3d
import math

TOOTH_COUNT = 18
GEAR_OUTER_RADIUS = 25.4
GEAR_ROOT_RADIUS = 20.51
GEAR_THICKNESS = 25.0
BOSS_RADIUS = 20.0
BOSS_HEIGHT = 15.0
BORE_RADIUS = 10.0

root = s3d.extrude("Gear", s3d.circle(2 * GEAR_ROOT_RADIUS), GEAR_THICKNESS)
tooth_width = 2 * GEAR_OUTER_RADIUS * math.tan(math.radians(7.0))
tooth_length = GEAR_OUTER_RADIUS - GEAR_ROOT_RADIUS + 2
tooth = s3d.extrude("Tooth", s3d.rect(tooth_length, tooth_width), GEAR_THICKNESS)
teeth = s3d.at(tooth, on=s3d.ring(TOOTH_COUNT, (GEAR_ROOT_RADIUS + GEAR_OUTER_RADIUS) / 2 - 1))
s3d.join(root, teeth)
s3d.join(root, s3d.at(s3d.cylinder("UpperBoss", 2 * BOSS_RADIUS, BOSS_HEIGHT), z=GEAR_THICKNESS))
s3d.hole(root, 2 * BORE_RADIUS)
