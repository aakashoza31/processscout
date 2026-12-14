import sand3d as s3d
import math
HUB_BASE_RADIUS = 30.0
HUB_TOP_RADIUS = 20.0
HUB_HEIGHT = 10.0
NUM_TEETH = 22
TOOTH_WIDTH = 6.0
TOOTH_HEIGHT = 8.0
FILLET_RADIUS = 0.5
half_w = TOOTH_WIDTH / 2
offset = HUB_TOP_RADIUS + half_w
notch_width = TOOTH_WIDTH * 0.4
notch_height = TOOTH_HEIGHT * 0.6
notch_offset_y = TOOTH_HEIGHT * 0.2
gear = s3d.extrude("Gear", s3d.circle(2 * HUB_BASE_RADIUS), HUB_HEIGHT, taper=math.degrees(math.atan((HUB_BASE_RADIUS - HUB_TOP_RADIUS) / HUB_HEIGHT)))
teeth = s3d.at(s3d.box("Tooth", TOOTH_WIDTH, TOOTH_HEIGHT, HUB_HEIGHT), x=offset, on=s3d.ring(NUM_TEETH, 0))
s3d.join(gear, teeth)
notches = s3d.at(s3d.box("Tooth notch", notch_width, notch_height, HUB_HEIGHT * 2), x=offset, y=notch_offset_y, z=-HUB_HEIGHT / 2, on=s3d.ring(NUM_TEETH, 0))
s3d.cut(gear, notches)
s3d.fillet(gear, FILLET_RADIUS, edges="top")