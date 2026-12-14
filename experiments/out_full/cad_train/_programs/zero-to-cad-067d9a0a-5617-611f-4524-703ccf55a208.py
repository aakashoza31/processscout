import sand3d as s3d

PIPE_RADIUS = 8
CENTRAL_LENGTH = 60
BRANCH_LENGTH = 40
BRANCH_OFFSET = 6.0
FILLET_RADIUS = 1.5

central = s3d.at(s3d.cylinder("central", 2 * PIPE_RADIUS, 2 * CENTRAL_LENGTH), y=-BRANCH_OFFSET / 2)
branch = s3d.at(s3d.cylinder("branch", 2 * PIPE_RADIUS, 2 * BRANCH_LENGTH), x=-BRANCH_LENGTH, y=BRANCH_OFFSET / 2, z=CENTRAL_LENGTH, ry=90)
union = s3d.join(central, branch)
s3d.fillet(union, FILLET_RADIUS)