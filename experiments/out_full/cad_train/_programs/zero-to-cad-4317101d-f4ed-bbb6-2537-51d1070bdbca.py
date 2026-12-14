import sand3d as s3d

MAIN_DIAMETER = 30
BRANCH_DIAMETER = 20
WALL_THICKNESS = 2
MAIN_LENGTH = 80
BRANCH_LENGTH = 50
JUNCTION_FILLET_RADIUS = 1.0
END_CHAMFER = 0.8
FLANGE_THICKNESS = 4
FLANGE_RADIUS = 50
HOLE_DIAMETER = 6
HOLE_OFFSET = FLANGE_RADIUS - 5

main_outer = s3d.cylinder("main outer", MAIN_DIAMETER, 2 * MAIN_LENGTH)
main_outer = s3d.at(main_outer, z=4)
branch_outer = s3d.cylinder("branch outer", BRANCH_DIAMETER, 2 * BRANCH_LENGTH)
branch_outer = s3d.at(branch_outer, x=-BRANCH_LENGTH, z=84, ry=90)
s3d.join(main_outer, branch_outer)
main_bore = s3d.cylinder("main bore", MAIN_DIAMETER - 2 * WALL_THICKNESS, 2 * MAIN_LENGTH + 0.04)
main_bore = s3d.at(main_bore, z=3.98)
branch_bore = s3d.cylinder("branch bore", BRANCH_DIAMETER - 2 * WALL_THICKNESS, 2 * BRANCH_LENGTH + 0.04)
branch_bore = s3d.at(branch_bore, x=-BRANCH_LENGTH - 0.02, z=84, ry=90)
s3d.cut(main_outer, main_bore, branch_bore)

main_flange = s3d.cylinder("main flange", 2 * FLANGE_RADIUS, FLANGE_THICKNESS + 0.02)
main_flange = s3d.at(main_flange, z=0)
upper_main_flange = s3d.cylinder("main flange", 2 * FLANGE_RADIUS, FLANGE_THICKNESS + 0.02)
upper_main_flange = s3d.at(upper_main_flange, z=164)
branch_flange = s3d.cylinder("branch flange", 2 * FLANGE_RADIUS, FLANGE_THICKNESS + 0.02)
branch_flange = s3d.at(branch_flange, x=50, z=84, ry=90)
other_branch_flange = s3d.cylinder("branch flange", 2 * FLANGE_RADIUS, FLANGE_THICKNESS + 0.02)
other_branch_flange = s3d.at(other_branch_flange, x=-50, z=84, ry=-90)
s3d.join(main_outer, main_flange, upper_main_flange, branch_flange, other_branch_flange)

# Four bolt holes on each of the four flange faces.
s3d.hole(main_outer, HOLE_DIAMETER, on=s3d.ring(4, HOLE_OFFSET).move(z=0))
s3d.hole(main_outer, HOLE_DIAMETER, on=s3d.ring(4, HOLE_OFFSET).move(z=164))