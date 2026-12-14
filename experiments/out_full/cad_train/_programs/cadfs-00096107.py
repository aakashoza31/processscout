import sand3d as s3d

TUBE_RADIUS = 150
STRAIGHT_TO_BEND = 800
BEND_RADIUS = 400
VERTICAL_LENGTH = 7000 - BEND_RADIUS

path = s3d.spline([(600, 0, 7150), (-200, 0, 7150), (-482.843, 0, 7032.843), (-600, 0, 6750), (-600, 0, 150)], tangents=((-1, 0, 0), (0, 0, -1)))
solid = s3d.sweep("SweptSolid", s3d.circle(2 * TUBE_RADIUS), path)