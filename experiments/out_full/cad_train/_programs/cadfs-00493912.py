import sand3d as s3d

PLANE_SPACING = 25
RADIUS_BOTTOM = 16.7
RADIUS_MIDDLE = 36.61
RADIUS_TOP = 27.77

bottom = s3d.at(s3d.circle(2 * RADIUS_BOTTOM), on=s3d.Frame((0, 0, 0)))
middle = s3d.at(s3d.circle(2 * RADIUS_MIDDLE), on=s3d.Frame((0, 0, PLANE_SPACING)))
top = s3d.at(s3d.circle(2 * RADIUS_TOP), on=s3d.Frame((0, 0, 2 * PLANE_SPACING)))
shape = s3d.loft("Loft", bottom, middle, top)