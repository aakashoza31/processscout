import sand3d as s3d
import math
GEAR_HEIGHT = 15.0
TWIST_ANGLE = 180.0
RELIEF_RADIUS = 5.0
RELIEF_DEPTH = 2.0
SLOT_WIDTH = 2.0
SLOT_HEIGHT = 4.0
SLOT_DEPTH = 3.0
SLOT_PATTERN_COUNT = 12
OUTER_RADIUS = 30.0
NUM_POINTS = 200
profile = []
for i in range(NUM_POINTS):
    t = 2 * math.pi * i / NUM_POINTS
    if int(math.floor(t / (math.pi / 5))) % 2 == 0:
        x = (20.0 + 5.0) * math.cos(t) - 5.0 * math.cos(20.0 / 5.0 * t + t)
        y = (20.0 + 5.0) * math.sin(t) - 5.0 * math.sin(20.0 / 5.0 * t + t)
    else:
        x = (20.0 - 5.0) * math.cos(t) + 5.0 * math.cos(20.0 / 5.0 * t - t)
        y = (20.0 - 5.0) * math.sin(t) + 5.0 * math.sin(-(20.0 / 5.0 * t - t))
    profile.append((x, y))
gear = s3d.extrude("Gear", s3d.poly(profile), GEAR_HEIGHT, twist=TWIST_ANGLE)
s3d.hole(gear, RELIEF_RADIUS * 2, depth=RELIEF_DEPTH, on=(0, 0, GEAR_HEIGHT))
slot = s3d.box("slot", SLOT_WIDTH, SLOT_HEIGHT, SLOT_DEPTH + 1.0)
slots = s3d.at(slot, on=s3d.ring(SLOT_PATTERN_COUNT, OUTER_RADIUS - SLOT_DEPTH / 2), z=GEAR_HEIGHT / 2)
s3d.cut(gear, slots)