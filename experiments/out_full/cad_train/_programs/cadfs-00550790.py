import sand3d as s3d

RAIL_LENGTH = 289.46
RAIL_OFFSET = 25.0
END_DEPTH = 7.0
RAIL_X_LEFT = -57.44
RAIL_X_RIGHT = -47.44
RAIL_Y_TOP = 38.99
RAIL_Y_BOTTOM = 30.59
RAIL_STEP = 1.0
RAIL_NOTCH_HEIGHT = 2.5
RAIL_INNER_HEIGHT = 3.4
RAIL_NOTCH_WIDTH = 2.0
RAIL_SEPARATION = 118.0
SECOND_RAIL_Y_OFFSET = 0.0808

X_CENTER = (RAIL_X_LEFT + RAIL_X_RIGHT - RAIL_SEPARATION) / 2
Y_CENTER = (RAIL_Y_BOTTOM + RAIL_Y_TOP + SECOND_RAIL_Y_OFFSET) / 2


def rail(x_left, y_offset):
    x_right = x_left + (RAIL_X_RIGHT - RAIL_X_LEFT)
    y_bottom = RAIL_Y_BOTTOM + y_offset - Y_CENTER
    y_top = RAIL_Y_TOP + y_offset - Y_CENTER
    y_notch = y_bottom + RAIL_NOTCH_HEIGHT
    y_inner = y_notch + RAIL_INNER_HEIGHT
    x_left -= X_CENTER
    x_right -= X_CENTER
    x_inner_left = x_left + RAIL_STEP
    x_inner_right = x_inner_left + RAIL_NOTCH_WIDTH
    profile = s3d.poly([(x_left, y_top), (x_right, y_top), (x_right, y_bottom), (x_inner_left, y_bottom), (x_inner_left, y_notch), (x_inner_right, y_notch), (x_inner_right, y_inner), (x_left, y_inner)])
    return s3d.extrude("rail", profile, RAIL_LENGTH)

first_rail = s3d.at(rail(RAIL_X_LEFT, 0), z=7)
second_rail = s3d.at(rail(RAIL_X_LEFT - RAIL_SEPARATION, SECOND_RAIL_Y_OFFSET), z=7)
connector = s3d.at(s3d.extrude("connector", s3d.rect(RAIL_X_RIGHT - (RAIL_X_LEFT - RAIL_SEPARATION), RAIL_Y_TOP - RAIL_Y_BOTTOM), END_DEPTH), x=(RAIL_X_RIGHT + RAIL_X_LEFT - RAIL_SEPARATION) / 2 - X_CENTER, y=(RAIL_Y_TOP + RAIL_Y_BOTTOM) / 2 - Y_CENTER)
s3d.join(first_rail, second_rail, connector)