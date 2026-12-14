import sand3d as s3d

OUTER_RADIUS = 50
INNER_RADIUS = 45
BODY_HEIGHT = 40
FLOOR_THICKNESS = 5
NOTCH_HALF_WIDTH = 5
NOTCH_BOTTOM = 34
NOTCH_HEIGHT = BODY_HEIGHT - NOTCH_BOTTOM
NOTCH_DEPTH = 50

body = s3d.cylinder("Cup", 2 * OUTER_RADIUS, BODY_HEIGHT)
cavity = s3d.at(s3d.cylinder("cavity", 2 * INNER_RADIUS, BODY_HEIGHT - FLOOR_THICKNESS), z=FLOOR_THICKNESS)
s3d.cut(body, cavity)
notch_tool = s3d.at(s3d.box("rim notch", 2 * NOTCH_HALF_WIDTH, NOTCH_DEPTH, NOTCH_HEIGHT), z=NOTCH_BOTTOM, y=OUTER_RADIUS)
s3d.cut(body, s3d.at(notch_tool, on=s3d.ring(4, 0)))