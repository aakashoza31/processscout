import sand3d as s3d

MAIN_DIAMETER = 60.0
BRANCH_DIAMETER = 40.0
WALL_THICKNESS = 5.0
MAIN_LENGTH = 100.0
BRANCH_LENGTH = 80.0
KEY_WIDTH = 10.0
KEY_DEPTH = 4.0
FILLET_RADIUS = 3.0

main_outer = s3d.at(s3d.cylinder("main outer", MAIN_DIAMETER, MAIN_LENGTH), x=-10)
branch_outer = s3d.at(s3d.cylinder("branch outer", BRANCH_DIAMETER, BRANCH_LENGTH), x=20, y=40, z=50, rx=90)
s3d.join(main_outer, branch_outer)
s3d.fillet(main_outer, FILLET_RADIUS, edges="all")
main_inner = s3d.at(s3d.cylinder("main cavity", MAIN_DIAMETER - 2 * WALL_THICKNESS, MAIN_LENGTH - 2 * WALL_THICKNESS), x=-10, z=5)
branch_inner = s3d.at(s3d.cylinder("branch cavity", BRANCH_DIAMETER - 2 * WALL_THICKNESS, BRANCH_LENGTH - 2 * WALL_THICKNESS), x=20, y=35, z=50, rx=90)
s3d.join(main_inner, branch_inner)
s3d.cut(main_outer, main_inner)
keyway = s3d.at(s3d.box("keyway cutter", KEY_WIDTH, KEY_DEPTH, BRANCH_LENGTH + 2), x=38, y=0, z=9)
s3d.cut(main_outer, keyway)