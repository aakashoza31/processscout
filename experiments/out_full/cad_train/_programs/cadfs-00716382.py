import sand3d as s3d
HALF_WIDTH = 50.0
HALF_HEIGHT = 20.0
SIDE_HALF_HEIGHT = 13.3
TOP_ARC_X = 43.34
TOP_ARC_Y = 21.6
TOP_ARC_MID_Y = 26.35
CORNER_MID_X = 48.13
CORNER_MID_Y = 18.62
ELLIPSE_MAJOR_RADIUS = 40.0
ELLIPSE_MINOR_RADIUS = 22.5
TOP_RADIUS = 20.0
BOTTOM_Z = 0.0
ELLIPSE_Z = 50.0
TOP_Z = 125.0
bottom = s3d.at(s3d.superellipse(2 * HALF_WIDTH, 2 * TOP_ARC_MID_Y, n=3), z=BOTTOM_Z)
ellipse = s3d.at(s3d.ellipse(2 * ELLIPSE_MAJOR_RADIUS, 2 * ELLIPSE_MINOR_RADIUS), z=ELLIPSE_Z)
top = s3d.at(s3d.circle(2 * TOP_RADIUS), z=TOP_Z)
s3d.loft("LoftedPart", bottom, ellipse, top)