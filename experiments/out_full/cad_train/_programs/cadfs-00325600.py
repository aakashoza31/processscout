import sand3d as s3d
SPHERE_RADIUS = 16
FRONT_HOLE_DIAMETER = 20.2
RIGHT_HOLE_DIAMETER = 7

part = s3d.sphere("Part", 2 * SPHERE_RADIUS)
s3d.hole(part, FRONT_HOLE_DIAMETER, on=s3d.Frame(origin=(0, 0, SPHERE_RADIUS), normal=(0, 1, 0), up=(0, 0, 1)))
s3d.hole(part, RIGHT_HOLE_DIAMETER, on=s3d.Frame(origin=(0, 0, SPHERE_RADIUS), normal=(1, 0, 0), up=(0, 0, 1)))