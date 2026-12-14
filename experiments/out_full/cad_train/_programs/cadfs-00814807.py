import sand3d as s3d

BODY_LENGTH = 76.2
BODY_WIDTH = 50.8
BODY_HEIGHT = 25.4
MAIN_HOLE_RADIUS = 12.7
RECESS_DEPTH = 2.54
LEFT_RECESS_INNER_X = -29.21
LEFT_RECESS_OUTER_X = -35.56
MIDDLE_RECESS_HALF_WIDTH = 6.35
SLOPE_X0 = 19.05
SLOPE_X1 = 16.12
SLOPE_X2 = 34.68
SLOPE_X3 = 31.75
SLOPE_BOTTOM_Z = 20.32
BOSS_RADIUS = 4.7625
BOSS_LENGTH = 12.7

body = s3d.box("Body", BODY_LENGTH, BODY_WIDTH, BODY_HEIGHT)
s3d.hole(body, 2 * MAIN_HOLE_RADIUS)
s3d.pocket(body, s3d.rect(LEFT_RECESS_OUTER_X - LEFT_RECESS_INNER_X, BODY_WIDTH + 2), depth=RECESS_DEPTH, on=body.face("top").move(x=(LEFT_RECESS_OUTER_X + LEFT_RECESS_INNER_X) / 2))
s3d.pocket(body, s3d.rect(2 * MIDDLE_RECESS_HALF_WIDTH, BODY_WIDTH + 2), depth=RECESS_DEPTH, on=body.face("top"))
slope = s3d.extrude("Sloped recess", s3d.poly([(SLOPE_X0, BODY_HEIGHT), (SLOPE_X1, SLOPE_BOTTOM_Z), (SLOPE_X2, SLOPE_BOTTOM_Z), (SLOPE_X3, BODY_HEIGHT)]), BODY_WIDTH + 2, both=True)
slope = s3d.transform(slope, rx=90)
s3d.cut(body, slope)
boss = s3d.cylinder("Side boss", 2 * BOSS_RADIUS, BOSS_LENGTH)
boss = s3d.at(boss, x=BODY_LENGTH / 2, y=0, z=BODY_HEIGHT / 2, ry=90)
body = s3d.transform(body, x=-6.35)
boss = s3d.transform(boss, x=-6.35)