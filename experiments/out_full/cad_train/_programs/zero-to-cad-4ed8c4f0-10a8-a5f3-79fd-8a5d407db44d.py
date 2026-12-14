import sand3d as s3d

MAIN_DIAMETER = 40.0
BRANCH_DIAMETER = 30.0
MAIN_LENGTH = 80.0
BRANCH_LENGTH = 50.0
WALL_THICKNESS = 3.0
VENT_HOLE_DIAMETER = 5.0
VENT_HOLE_COUNT = 8
VENT_HOLE_PATTERN_RADIUS = 12.0
CHAMFER_SIZE = 1.0
MOUNT_HOLE_DIAMETER = 6.0
MOUNT_HOLE_SPACING = 30.0

main = s3d.cylinder("main", MAIN_DIAMETER, MAIN_LENGTH)
branch = s3d.at(s3d.cylinder("branch", BRANCH_DIAMETER, BRANCH_LENGTH), x=-BRANCH_LENGTH / 2, y=0, z=MAIN_LENGTH / 2, ry=90)
tee = s3d.join(main, branch)
main_void = s3d.at(s3d.cylinder("main cavity", MAIN_DIAMETER - 2 * WALL_THICKNESS, MAIN_LENGTH - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
branch_void = s3d.at(s3d.cylinder("branch cavity", BRANCH_DIAMETER - 2 * WALL_THICKNESS, BRANCH_LENGTH - 2 * WALL_THICKNESS), x=-BRANCH_LENGTH / 2 + WALL_THICKNESS, y=0, z=MAIN_LENGTH / 2, ry=90)
void = s3d.join(main_void, branch_void)
s3d.cut(tee, void)
s3d.chamfer(tee, CHAMFER_SIZE, angle=30)
s3d.hole(tee, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 1, MOUNT_HOLE_SPACING).move(z=MAIN_LENGTH / 2))
vents = s3d.ring(VENT_HOLE_COUNT, VENT_HOLE_PATTERN_RADIUS, on=s3d.Frame((BRANCH_LENGTH / 2, 0, MAIN_LENGTH / 2), normal=(1, 0, 0)))
s3d.hole(tee, VENT_HOLE_DIAMETER, on=vents, depth=2 * WALL_THICKNESS)