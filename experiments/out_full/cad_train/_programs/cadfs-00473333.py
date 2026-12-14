import sand3d as s3d

OUTER_RADIUS = 26
INNER_RADIUS = 18
THICKNESS = 2
BAR_LEFT_X = -14
BAR_RIGHT_X = -12
BAR_TOP_Y = 15.07
BAR_BOTTOM_Y = -17.06

annulus = s3d.tube("annulus", 2 * OUTER_RADIUS, 2 * INNER_RADIUS, THICKNESS)
bar = s3d.at(s3d.box("bar", BAR_RIGHT_X - BAR_LEFT_X, BAR_TOP_Y - BAR_BOTTOM_Y, THICKNESS), x=(BAR_LEFT_X + BAR_RIGHT_X) / 2, y=(BAR_TOP_Y + BAR_BOTTOM_Y) / 2)
s3d.join(annulus, bar)