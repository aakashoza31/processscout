import sand3d as s3d
SPHERE_RADIUS = 40.0
SPHERE_DIAMETER = 2.0 * SPHERE_RADIUS
BORE_RADIUS = 12.5
BORE_DEPTH = 100.0
body = s3d.sphere("SphericalBody", SPHERE_DIAMETER)
s3d.hole(body, 2.0 * BORE_RADIUS, on=s3d.Frame((0, 0, SPHERE_RADIUS), normal=(1, 0, 0)))