import sand3d as s3d
TEETH = 45
GEAR_RADIUS = 14.07
GROOVE_RADIUS = 13.28
GEAR_HEIGHT = 9.0
HUB_RADIUS = 10.0
HUB_HEIGHT = 7.0
BORE_RADIUS = 3.9395
KEY_HALF_WIDTH = 2.7515
KEY_INNER_Y = 5.142
KEY_OUTER_Y = 7.442
KEY_DEPTH = 6.784
SIDE_HOLE_RADIUS = 1.395
SIDE_HOLE_Z = 12.512
SIDE_HOLE_DEPTH = 15.0
gear = s3d.gear("gear", TEETH, (GEAR_RADIUS + GROOVE_RADIUS) / TEETH, GEAR_HEIGHT, bore=0)
hub = s3d.at(s3d.cylinder("hub", HUB_RADIUS * 2, HUB_HEIGHT), z=GEAR_HEIGHT)
s3d.join(gear, hub)
s3d.hole(gear, BORE_RADIUS * 2)
key_length = KEY_OUTER_Y - KEY_INNER_Y
key_center_y = (KEY_INNER_Y + KEY_OUTER_Y) / 2
key = s3d.at(s3d.box("keyway", KEY_HALF_WIDTH * 2, key_length, KEY_DEPTH + 1), y=key_center_y, z=GEAR_HEIGHT + HUB_HEIGHT - KEY_DEPTH)
s3d.cut(gear, key)
side = s3d.at(s3d.cylinder("side hole", SIDE_HOLE_RADIUS * 2, SIDE_HOLE_DEPTH), y=0, z=SIDE_HOLE_Z, rx=90)
s3d.cut(gear, side)