import sand3d as s3d

CIRCLE_RADIUS = 33.05
HALF_WIDTH = 32.62
BOTTOM_Y = -29.98
TOP_Y = 42.54
LOFT_HEIGHT = 51.3

profile_y = (BOTTOM_Y + TOP_Y) / 2
profile_height = TOP_Y - BOTTOM_Y
origin_shift_y = -profile_y
bottom = s3d.at(s3d.circle(2 * CIRCLE_RADIUS), y=origin_shift_y)
top = s3d.at(s3d.rect(2 * HALF_WIDTH, profile_height), y=0, z=LOFT_HEIGHT)
loft = s3d.loft("Loft", bottom, top)