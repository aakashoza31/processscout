import sand3d as s3d

MAIN_RADIUS = 12.7
SMALL_RADIUS = MAIN_RADIUS / 2
MAIN_DEPTH = 50.8
SMALL_DEPTH = 25.4

main = s3d.cylinder("SteppedCylinder", MAIN_RADIUS * 2, MAIN_DEPTH)
small = s3d.at(s3d.cylinder("upper_step", SMALL_RADIUS * 2, SMALL_DEPTH), z=MAIN_DEPTH)
s3d.join(main, small)
