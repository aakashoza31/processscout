import sand3d as s3d
MAIN_OUTER_D = 20.0
WALL_THICKNESS = 2.0
MAIN_INNER_D = MAIN_OUTER_D - 2 * WALL_THICKNESS
MAIN_LENGTH = 80.0
BRANCH_OUTER_D = 24.0
BRANCH_INNER_D = BRANCH_OUTER_D - 2 * WALL_THICKNESS
BRANCH_LENGTH = 50.0
FILLET_RADIUS = 0.5
END_HOLE_D = 5.0
END_HOLE_SPACING = 30.0
main = s3d.revolve("main", [(MAIN_INNER_D / 2, 0), (MAIN_OUTER_D / 2, 0), (MAIN_OUTER_D / 2, MAIN_LENGTH), (MAIN_INNER_D / 2, MAIN_LENGTH)])
main = s3d.transform(main, x=-6, y=-45, z=12, rx=-90)
branch = s3d.revolve("branch", [(MAIN_INNER_D / 2, 0), (BRANCH_INNER_D / 2, BRANCH_LENGTH), (BRANCH_OUTER_D / 2, BRANCH_LENGTH), (MAIN_OUTER_D / 2, 0)])
branch = s3d.transform(branch, x=4, y=-5, z=12, rx=-90)
s3d.join(main, branch)
s3d.soften(main, FILLET_RADIUS, angle=30)