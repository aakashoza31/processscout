import sand3d as s3d

SPHERE_RADIUS = 76.2
SPHERE_CENTER_X = 1.8
HOLE_RADIUS = 12.7

part = s3d.sphere("Part", 2 * SPHERE_RADIUS)
s3d.at(part, x=0, y=0)
s3d.hole(part, 2 * HOLE_RADIUS, on=[s3d.Frame((0, 0, SPHERE_RADIUS), (1, 0, 0)), s3d.Frame((-SPHERE_CENTER_X, 0, SPHERE_RADIUS), (0, 1, 0)), s3d.Frame((-SPHERE_CENTER_X, 0, SPHERE_RADIUS), (0, 0, 1))])