import sand3d as s3d

MAIN_DIAMETER = 40
BRANCH_DIAMETER = 30
WALL_THICKNESS = 5
TEE_LENGTH_MAIN = 100
BRANCH_LENGTH = 50
POCKET_WIDTH = 30
POCKET_HEIGHT = 20
POCKET_DEPTH = 3
SENSOR_HOLE_DIAMETER = 10
SENSOR_HOLE_DEPTH = 4
FILLET_RADIUS = 0.8
MOUNT_HOLE_DIAMETER = 6

main = s3d.cylinder("main", MAIN_DIAMETER + 2 * WALL_THICKNESS, TEE_LENGTH_MAIN)
branch = s3d.at(s3d.cylinder("branch", BRANCH_DIAMETER + 2 * WALL_THICKNESS, BRANCH_LENGTH), rx=90, y=BRANCH_LENGTH / 2, z=TEE_LENGTH_MAIN / 2)
s3d.join(main, branch)
main_bore = s3d.at(s3d.cylinder("main passage", MAIN_DIAMETER, TEE_LENGTH_MAIN + 2 * WALL_THICKNESS), z=-WALL_THICKNESS)
branch_bore = s3d.at(s3d.cylinder("branch passage", BRANCH_DIAMETER, BRANCH_LENGTH + 2 * WALL_THICKNESS), rx=90, y=(BRANCH_LENGTH + 2 * WALL_THICKNESS) / 2, z=TEE_LENGTH_MAIN / 2)
s3d.cut(main, main_bore, branch_bore)
pocket_y = BRANCH_LENGTH / 2 - POCKET_DEPTH / 2
pocket = s3d.at(s3d.box("sensor recess", POCKET_WIDTH, POCKET_DEPTH, POCKET_HEIGHT), y=pocket_y, z=TEE_LENGTH_MAIN / 2)
s3d.cut(main, pocket)
s3d.soften(main, FILLET_RADIUS, angle=30)