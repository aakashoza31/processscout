import sand3d as s3d

RADIUS = 1.27
HALF_LENGTH = 25.4
FULL_LENGTH = 2 * HALF_LENGTH

vertical = s3d.cylinder("VerticalCylinder", 2 * RADIUS, FULL_LENGTH)
horizontal = s3d.cylinder("HorizontalCylinder", 2 * RADIUS, FULL_LENGTH)
horizontal = s3d.transform(horizontal, z=-HALF_LENGTH)
horizontal = s3d.transform(horizontal, ry=90)
horizontal = s3d.transform(horizontal, z=HALF_LENGTH)
s3d.join(vertical, horizontal)