import sand3d as s3d
MAIN_RADIUS = 1.27
MAIN_HALF_LENGTH = 30.0
MAIN_LENGTH = 2.0 * MAIN_HALF_LENGTH
BRANCH_RADIUS = MAIN_RADIUS
BRANCH_LENGTH = 30.0
MAIN_BORE_RADIUS = 1.14
SECONDARY_MAIN_BORE_RADIUS = 1.14
SECONDARY_MAIN_BORE_DEPTH = 68.19
BRANCH_BORE_RADIUS = 1.17
BRANCH_BORE_DEPTH = 29.9
main = s3d.at(s3d.cylinder("main", 2 * MAIN_RADIUS, MAIN_LENGTH), z=-MAIN_HALF_LENGTH)
branch = s3d.at(s3d.cylinder("branch", 2 * BRANCH_RADIUS, BRANCH_LENGTH), ry=90)
main = s3d.join(main, branch)
main = s3d.hole(main, 2 * MAIN_BORE_RADIUS)
branch_bore = s3d.at(s3d.cylinder("branch bore", 2 * BRANCH_BORE_RADIUS, BRANCH_BORE_DEPTH), x=BRANCH_LENGTH - BRANCH_BORE_DEPTH, ry=90)
main = s3d.cut(main, branch_bore)
