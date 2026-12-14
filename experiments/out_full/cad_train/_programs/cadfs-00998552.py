import sand3d as s3d

SPHERE_RADIUS = 76.2
HOLE_DIAMETER = 13.4874

part = s3d.sphere("Revolved sphere with through hole", 2 * SPHERE_RADIUS)
s3d.hole(part, HOLE_DIAMETER, on=s3d.Frame((0, SPHERE_RADIUS + 1, SPHERE_RADIUS), normal=(0, 1, 0)), depth=2 * SPHERE_RADIUS + 2)