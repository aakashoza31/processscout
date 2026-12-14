import sand3d as s3d

STRAIGHT_START_X = 93.9
FIRST_BEND_X = 95.0
FIRST_BEND_START_Y = -1.1
FIRST_BEND_END_Y = -3.9
SECOND_BEND_END_X = 96.1
PATH_END_X = 100.0
SECOND_BEND_Y = -5.0
BEND_RADIUS = FIRST_BEND_X - STRAIGHT_START_X
TUBE_RADIUS = 1.0

path = s3d.spline([(-50, 2.5, 1), (-20, 2.5, 1), (43.9, 2.5, 1), (44.6, 2.3, 1), (45.0, 1.4, 1), (45.0, 0.7, 1), (45.0, -0.7, 1), (45.2, -1.4, 1), (46.0, -1.8, 1), (46.1, -1.8, 1), (49, -2.5, 1)])
tube = s3d.sweep("SweptTube", s3d.circle(2 * TUBE_RADIUS), path)
tube = s3d.at(tube, y=-0.5)