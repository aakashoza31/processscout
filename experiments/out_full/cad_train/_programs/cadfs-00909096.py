import sand3d as s3d

PLATE_RADIUS = 63.5
PLATE_DEPTH = 6.35
FEATURE_OFFSET = 25.4
POST_DEPTH = 8.89

# Measured post centre coordinates in millimetres, rounded to hundredths.
POST_CENTERS = [(-55.89, -3.67), (-30.24, 10.01), (-12.47, 6.24), (10.23, 3.19), (19.95, -12.61), (50.35, -4.59), (48.91, 17.95)]
# The matching measured post radii, rounded to hundredths of a millimetre.
POST_RADII = [4.45, 3.18, 3.18, 2.54, 3.43, 3.18, 4.45]

def post(x, y, radius):
    return s3d.at(s3d.cylinder("post", radius * 2, POST_DEPTH), x=x, y=y)

plate = s3d.cylinder("plate", PLATE_RADIUS * 2, PLATE_DEPTH)
posts = [post(center[0], center[1], radius) for center, radius in zip(POST_CENTERS, POST_RADII)]
s3d.join(plate, posts)