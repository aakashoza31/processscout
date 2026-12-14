import sand3d as s3d
import math

HUB_RADIUS = 15.0
RIM_RADIUS = 45.0
GEAR_WIDTH = 20.0
STEP_HEIGHT = 2.0
KEY_WIDTH = 5.0
KEY_DEPTH = 8.0
TOOTH_COUNT = 24
TOOTH_WIDTH = 6.0
TOOTH_DEPTH = 5.0

body = s3d.extrude("Gear", s3d.circle(2 * HUB_RADIUS), GEAR_WIDTH, taper=-math.degrees(math.atan((RIM_RADIUS - HUB_RADIUS) / GEAR_WIDTH)))
teeth = s3d.at(s3d.box("Tooth", TOOTH_WIDTH, TOOTH_DEPTH, GEAR_WIDTH), on=s3d.ring(TOOTH_COUNT, RIM_RADIUS - TOOTH_DEPTH / 2))
s3d.join(body, teeth)
keyway = s3d.at(s3d.box("Keyway cutter", KEY_WIDTH + 2.0, KEY_DEPTH + 2.0, GEAR_WIDTH + 2.0), y=HUB_RADIUS - KEY_DEPTH / 2, z=GEAR_WIDTH / 2 - 1.0)
s3d.cut(body, keyway)