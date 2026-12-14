import sand3d as s3d

MAIN_PIPE_RADIUS = 10.0
MAIN_PIPE_LENGTH = 80.0
BRANCH_PIPE_RADIUS = 8.0
BRANCH_PIPE_LENGTH = 50.0
BOSS_RADIUS = 5.0
BOSS_LENGTH = 12.0
BOSS_POSITION_ALONG_MAIN = 20.0
THREAD_DIAMETER = 4.0
THREAD_DEPTH = 6.0
CHAMFER_SIZE = 1.0
DRAIN_HOLE_DIAMETER = 4.0
DRAIN_HOLE_RADIUS = DRAIN_HOLE_DIAMETER / 2.0
HOLE_SPACING = 8.0
NUM_HOLES = 5
CUTTER_EXTRA_DEPTH = CHAMFER_SIZE * 2.0

main = s3d.extrude("main pipe", s3d.circle(2 * MAIN_PIPE_RADIUS), 2 * MAIN_PIPE_LENGTH)
branch = s3d.at(s3d.extrude("branch pipe", s3d.circle(2 * BRANCH_PIPE_RADIUS), 2 * BRANCH_PIPE_LENGTH, both=True), ry=90, z=MAIN_PIPE_LENGTH)
main = s3d.join(main, branch)
s3d.chamfer(main, CHAMFER_SIZE)

boss_start_x = MAIN_PIPE_RADIUS - BOSS_RADIUS
boss = s3d.at(s3d.extrude("boss", s3d.circle(2 * BOSS_RADIUS), BOSS_LENGTH, both=True), x=boss_start_x + BOSS_LENGTH / 2, ry=90, z=MAIN_PIPE_LENGTH + BOSS_POSITION_ALONG_MAIN)
s3d.hole(boss, THREAD_DIAMETER, depth=THREAD_DEPTH, on=s3d.Frame((boss_start_x, 0, MAIN_PIPE_LENGTH + BOSS_POSITION_ALONG_MAIN), normal=(1, 0, 0)))
main = s3d.join(main, boss)

drain_frame = s3d.Frame((0, -BRANCH_PIPE_RADIUS, MAIN_PIPE_LENGTH), normal=(0, -1, 0), up=(1, 0, 0))
drain_positions = [drain_frame.move(x=-BRANCH_PIPE_LENGTH / 2 + HOLE_SPACING / 2), drain_frame.move(x=-BRANCH_PIPE_LENGTH / 2 + 3 * HOLE_SPACING / 2), drain_frame.move(x=-BRANCH_PIPE_LENGTH / 2 + 5 * HOLE_SPACING / 2), drain_frame.move(x=-BRANCH_PIPE_LENGTH / 2 + 7 * HOLE_SPACING / 2), drain_frame.move(x=-BRANCH_PIPE_LENGTH / 2 + 9 * HOLE_SPACING / 2)]
s3d.hole(main, DRAIN_HOLE_DIAMETER, depth=2 * BRANCH_PIPE_RADIUS + CUTTER_EXTRA_DEPTH, on=drain_positions)