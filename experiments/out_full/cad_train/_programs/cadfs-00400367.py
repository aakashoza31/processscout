import sand3d as s3d

SMALL_RADIUS = 22.5
LARGE_RADIUS = 76.25
HEIGHT = 25.4

frustum = s3d.cone("Frustum", 2 * LARGE_RADIUS, HEIGHT, d2=2 * SMALL_RADIUS)
