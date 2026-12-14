import sand3d as s3d
import math
OUTER_X_MIN = -1.05
OUTER_X_MAX = 19.55
OUTER_Y_MIN = -1.0
OUTER_Y_MAX = 7.0
OUTER_CORNER_RADIUS = 0.5
INNER_X_MIN = 0.25
INNER_X_MAX = 18.25
INNER_Y_MIN = 0.0
INNER_Y_MAX = 5.5
INNER_CORNER_RADIUS = 0.5
DEPTH = 9.0
ELLIPSE_CENTER_X = 9.25
ELLIPSE_CENTER_Y = 4.5
ELLIPSE_MAJOR_RADIUS = 6.0
ELLIPSE_MINOR_RADIUS = 2.0
BOSS_RADIUS = 1.25
BOSS_DEPTH = 1.8
DRAFT_ANGLE = 3.0
body = s3d.extrude("Housing", s3d.rect(OUTER_X_MAX - OUTER_X_MIN, OUTER_Y_MAX - OUTER_Y_MIN, r=OUTER_CORNER_RADIUS), DEPTH)
body = s3d.at(body, x=(OUTER_X_MAX + OUTER_X_MIN) / 2, y=(OUTER_Y_MAX + OUTER_Y_MIN) / 2)
opening = s3d.extrude("Opening", s3d.rect(INNER_X_MAX - INNER_X_MIN, INNER_Y_MAX - INNER_Y_MIN, r=INNER_CORNER_RADIUS), DEPTH + 2)
opening = s3d.at(opening, x=(INNER_X_MAX + INNER_X_MIN) / 2, y=(INNER_Y_MAX + INNER_Y_MIN) / 2, z=-1)
s3d.cut(body, opening)
ellipse = s3d.extrude("EllipseCutter", s3d.ellipse(2 * ELLIPSE_MAJOR_RADIUS, 2 * ELLIPSE_MINOR_RADIUS), DEPTH + 2)
ellipse = s3d.at(ellipse, x=ELLIPSE_CENTER_X, y=ELLIPSE_CENTER_Y, z=-1)
s3d.cut(body, ellipse)
boss = s3d.extrude("Boss", s3d.circle(2 * BOSS_RADIUS), BOSS_DEPTH, taper=DRAFT_ANGLE)
boss = s3d.at(boss, x=ELLIPSE_CENTER_X, y=ELLIPSE_CENTER_Y, z=DEPTH - BOSS_DEPTH)
s3d.join(body, boss)