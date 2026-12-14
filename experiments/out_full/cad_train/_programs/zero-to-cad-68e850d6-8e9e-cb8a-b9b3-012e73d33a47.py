import sand3d as s3d

CYLINDER_HEIGHT = 20
MAIN_RADIUS = 10
CROSS_RADIUS = 5

main = s3d.cylinder("cyl1", MAIN_RADIUS * 2, CYLINDER_HEIGHT)
cross = s3d.at(s3d.cylinder("cyl2", CROSS_RADIUS * 2, CYLINDER_HEIGHT), x=-CYLINDER_HEIGHT / 2, z=CYLINDER_HEIGHT / 2, ry=90)
s3d.join(main, cross)