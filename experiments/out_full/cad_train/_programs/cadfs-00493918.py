import sand3d as s3d

LOWER_RADIUS = 27.83
MIDDLE_RADIUS = 57.59
UPPER_RADIUS = 43.1
PROFILE_SPACING = 25.0
TOTAL_HEIGHT = 2 * PROFILE_SPACING

lower = s3d.at(s3d.circle(2 * LOWER_RADIUS), z=0)
middle = s3d.at(s3d.circle(2 * MIDDLE_RADIUS), z=PROFILE_SPACING)
upper = s3d.at(s3d.circle(2 * UPPER_RADIUS), z=TOTAL_HEIGHT)
loft = s3d.loft("Loft", lower, middle, upper, follow=True)