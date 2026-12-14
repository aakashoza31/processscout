import sand3d as s3d

BODY_RADIUS = 14.1
BODY_DEPTH = 19.3
TOP_LOBE_CENTER_Y = 8.25
TOP_LOBE_RADIUS = 4.65
TOP_LOBE_HEIGHT = 1.4
PIN_RADIUS = 2.55
PIN_HEIGHT = 9.0
REAR_TAB_HALF_WIDTH = 7.35
REAR_TAB_TOP_Y = -12.03
REAR_TAB_BOTTOM_Y = -16.23
REAR_TAB_DEPTH = 16.7
SIDE_TAB_INNER_X = 13.62
SIDE_TAB_STRAIGHT_END_X = 17.47
SIDE_TAB_OUTER_CENTER_X = 17.47
SIDE_TAB_RADIUS = 3.65
SIDE_TAB_DEPTH = 1.1
SIDE_HOLE_CENTER_X = 17.4
SIDE_HOLE_RADIUS = 1.4

body = s3d.cylinder("Body", 2 * BODY_RADIUS, BODY_DEPTH)
rear_length = REAR_TAB_TOP_Y - REAR_TAB_BOTTOM_Y
rear = s3d.at(s3d.box("RearTab", 2 * REAR_TAB_HALF_WIDTH, rear_length, REAR_TAB_DEPTH), y=(REAR_TAB_TOP_Y + REAR_TAB_BOTTOM_Y) / 2, z=BODY_DEPTH - REAR_TAB_DEPTH)
s3d.join(body, rear)
lobe = s3d.at(s3d.cylinder("TopLobe", 2 * TOP_LOBE_RADIUS, TOP_LOBE_HEIGHT), y=TOP_LOBE_CENTER_Y, z=BODY_DEPTH)
s3d.join(body, lobe)
pin = s3d.at(s3d.cylinder("Pin", 2 * PIN_RADIUS, PIN_HEIGHT), y=TOP_LOBE_CENTER_Y, z=BODY_DEPTH)
s3d.join(body, pin)
tab_length = SIDE_TAB_STRAIGHT_END_X - SIDE_TAB_INNER_X

def side_tab(side):
    straight = s3d.at(s3d.box("SideTabStraight", tab_length, 2 * SIDE_TAB_RADIUS, SIDE_TAB_DEPTH), x=side * (SIDE_TAB_INNER_X + tab_length / 2), z=BODY_DEPTH - SIDE_TAB_DEPTH)
    rounded = s3d.at(s3d.cylinder("SideTabRound", 2 * SIDE_TAB_RADIUS, SIDE_TAB_DEPTH), x=side * SIDE_TAB_OUTER_CENTER_X, z=BODY_DEPTH - SIDE_TAB_DEPTH)
    tab = s3d.join(straight, rounded)
    s3d.hole(tab, 2 * SIDE_HOLE_RADIUS, depth=SIDE_TAB_DEPTH, on=(side * SIDE_HOLE_CENTER_X, 0))
    return tab

s3d.join(body, side_tab(-1), side_tab(1))