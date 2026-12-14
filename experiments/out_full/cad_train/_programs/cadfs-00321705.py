import sand3d as s3d

RADIUS = 20.0
DEPTH = 50.0

x_cylinder = s3d.extrude("x cylinder", s3d.circle(2 * RADIUS), DEPTH, both=True, on=s3d.Frame(normal=(1, 0, 0)))
y_cylinder = s3d.extrude("y cylinder", s3d.circle(2 * RADIUS), DEPTH, both=True, on=s3d.Frame(normal=(0, 1, 0)))
z_cylinder = s3d.extrude("z cylinder", s3d.circle(2 * RADIUS), DEPTH, both=True)
s3d.intersect(x_cylinder, y_cylinder)
s3d.intersect(x_cylinder, z_cylinder)