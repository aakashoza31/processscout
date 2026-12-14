import sand3d as s3d
import math
GEAR_BASE_RADIUS = 35.0
GEAR_TOOTH_DEPTH = 5.0
GEAR_OUTER_RADIUS = GEAR_BASE_RADIUS + GEAR_TOOTH_DEPTH
GEAR_THICKNESS = 12.0
FLANGE_OUTER_RADIUS = 50.0
FLANGE_THICKNESS = 6.0
BORE_RADIUS = 10.0
GROOVE_RADIUS = GEAR_BASE_RADIUS - 4.0
GROOVE_WIDTH = 2.0
NUM_PTS = 120

# Alternating rolling-circle curves define the internal tooth perimeter.
pts = []
for i in range(NUM_PTS):
    t = i / NUM_PTS * 2 * math.pi
    if int(math.floor(t / (2 * math.pi) * 12)) % 2 == 0:
        x = (GEAR_BASE_RADIUS + GEAR_TOOTH_DEPTH) * math.cos(t) - GEAR_TOOTH_DEPTH * math.cos(GEAR_BASE_RADIUS / GEAR_TOOTH_DEPTH * t + t)
        y = (GEAR_BASE_RADIUS + GEAR_TOOTH_DEPTH) * math.sin(t) - GEAR_TOOTH_DEPTH * math.sin(GEAR_BASE_RADIUS / GEAR_TOOTH_DEPTH * t + t)
    else:
        x = (GEAR_BASE_RADIUS - GEAR_TOOTH_DEPTH) * math.cos(t) + GEAR_TOOTH_DEPTH * math.cos(GEAR_BASE_RADIUS / GEAR_TOOTH_DEPTH * t - t)
        y = (GEAR_BASE_RADIUS - GEAR_TOOTH_DEPTH) * math.sin(t) + GEAR_TOOTH_DEPTH * math.sin(-(GEAR_BASE_RADIUS / GEAR_TOOTH_DEPTH * t - t))
    pts.append((x, y))
gear = s3d.extrude("Gear", s3d.poly(pts), GEAR_THICKNESS)
flange = s3d.at(s3d.tube("Flange", FLANGE_OUTER_RADIUS * 2, GEAR_OUTER_RADIUS * 2, FLANGE_THICKNESS), z=GEAR_THICKNESS)
s3d.join(gear, flange)
s3d.hole(gear, BORE_RADIUS * 2)
groove = s3d.at(s3d.tube("Groove", (GROOVE_RADIUS + GROOVE_WIDTH / 2) * 2, (GROOVE_RADIUS - GROOVE_WIDTH / 2) * 2, GEAR_THICKNESS / 2), z=GEAR_THICKNESS / 4)
s3d.cut(gear, groove)