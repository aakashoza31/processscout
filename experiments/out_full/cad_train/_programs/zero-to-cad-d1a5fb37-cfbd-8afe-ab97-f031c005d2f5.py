import sand3d as s3d

MAIN_OUTER_DIAMETER = 40.0
MAIN_WALL_THICKNESS = 4.0
BRANCH_OUTER_DIAMETER = 30.0
BRANCH_WALL_THICKNESS = 3.0
TEE_LENGTH_MAIN = 80.0
TEE_LENGTH_BRANCH = 60.0
HOLE_DIAMETER = 6.0
HOLE_COUNT = 8
CHAMFER_SIZE = 1.0
BOSS_HEIGHT = 15.0
BOSS_WIDTH = 20.0
BOSS_THICKNESS = 5.0
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_SPACING = 30.0

main_outer = MAIN_OUTER_DIAMETER
main_inner = MAIN_OUTER_DIAMETER - 2 * MAIN_WALL_THICKNESS
branch_outer = BRANCH_OUTER_DIAMETER
branch_inner = BRANCH_OUTER_DIAMETER - 2 * BRANCH_WALL_THICKNESS
main = s3d.at(s3d.cylinder("tee", main_outer, TEE_LENGTH_MAIN), x=-25, z=15)
branch = s3d.at(s3d.cylinder("branch", branch_outer, TEE_LENGTH_BRANCH), x=-25, z=15, ry=90)
s3d.join(main, branch)
main_bore = s3d.at(s3d.cylinder("main bore", main_inner, TEE_LENGTH_MAIN + 2), x=-25, z=14)
branch_bore = s3d.at(s3d.cylinder("branch bore", branch_inner, TEE_LENGTH_BRANCH + 2), x=-26, z=15, ry=90)
s3d.cut(main, main_bore, branch_bore)
boss = s3d.at(s3d.box("boss", BOSS_WIDTH, BOSS_THICKNESS, BOSS_HEIGHT), x=35, z=15)
s3d.join(main, boss)
hole_tool = s3d.at(s3d.cylinder("radial cutter", HOLE_DIAMETER, MAIN_OUTER_DIAMETER * 2), x=HOLE_DIAMETER * 0 + 0, z=0, ry=90)
hole_frames = s3d.ring(HOLE_COUNT, MAIN_OUTER_DIAMETER / 2 - HOLE_DIAMETER / 2, on=s3d.Frame((-25, 0, 55)))
s3d.cut(main, s3d.at(hole_tool, on=hole_frames))
mount_frames = s3d.grid(3, 1, MOUNT_HOLE_SPACING / 2, on=s3d.Frame((45, 0, 0)))
s3d.hole(main, MOUNT_HOLE_DIAMETER, depth=BOSS_HEIGHT + 2, on=mount_frames)
s3d.chamfer(main, CHAMFER_SIZE, angle=30)