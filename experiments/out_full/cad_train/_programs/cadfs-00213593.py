import sand3d as s3d
DEPTH = 100.0
HOLE_RADIUS = 2.1
RIGHT_CENTER = 10.14
LEFT_CENTER = -9.86
OUTER_LEFT = -19.86
OUTER_RIGHT = 20.14
OUTER_BOTTOM = -10.0
OUTER_TOP = 10.0
BRIDGE_THICKNESS = 2.0
WEB_WIDTH = 2.0
HUB_WIDTH = 6.0
HUB_HEIGHT = 8.0
FIN_DEPTH = 2.0
CORNER_RADIUS = 1.0

def hub(center):
    h = s3d.box("hub", HUB_WIDTH, HUB_HEIGHT, DEPTH)
    h = s3d.at(h, x=center)
    lf = s3d.at(s3d.box("left_fin", 4.0, FIN_DEPTH, DEPTH), x=center - HUB_WIDTH / 2 - 2.0)
    rf = s3d.at(s3d.box("right_fin", 4.0, FIN_DEPTH, DEPTH), x=center + HUB_WIDTH / 2 + 2.0)
    low = s3d.at(s3d.box("lower_fin", FIN_DEPTH, 4.0, DEPTH), x=center, y=-HUB_HEIGHT / 2 - 2.0)
    up = s3d.at(s3d.box("upper_fin", FIN_DEPTH, 4.0, DEPTH), x=center, y=HUB_HEIGHT / 2 + 2.0)
    ol = s3d.at(s3d.box("outer_left", 2.0, 18.0, DEPTH), x=center - 7.0)
    orr = s3d.at(s3d.box("outer_right", 2.0, 18.0, DEPTH), x=center + 7.0)
    return s3d.join(h, lf, rf, low, up, ol, orr)

base = s3d.box("lower_bridge", OUTER_RIGHT - OUTER_LEFT, BRIDGE_THICKNESS, DEPTH)
base = s3d.at(base, x=(OUTER_LEFT + OUTER_RIGHT) / 2, y=OUTER_BOTTOM + BRIDGE_THICKNESS / 2)
upper = s3d.box("upper_bridge", OUTER_RIGHT - OUTER_LEFT, BRIDGE_THICKNESS, DEPTH)
upper = s3d.at(upper, x=(OUTER_LEFT + OUTER_RIGHT) / 2, y=OUTER_TOP - BRIDGE_THICKNESS / 2)
base = s3d.join(base, upper, hub(LEFT_CENTER), hub(RIGHT_CENTER))
left_end = s3d.box("far_left_member", WEB_WIDTH, 18.0, DEPTH)
left_end = s3d.at(left_end, x=OUTER_LEFT + WEB_WIDTH / 2)
right_end = s3d.box("far_right_member", WEB_WIDTH, 18.0, DEPTH)
right_end = s3d.at(right_end, x=OUTER_RIGHT - WEB_WIDTH / 2)
base = s3d.join(base, left_end, right_end)
s3d.hole(base, HOLE_RADIUS * 2, on=[s3d.Frame((LEFT_CENTER, 0, 0)), s3d.Frame((RIGHT_CENTER, 0, 0))])