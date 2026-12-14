import sand3d as s3d
MAIN_PIPE_RADIUS = 5
MAIN_PIPE_LENGTH = 60
BRANCH_PIPE_RADIUS = 5
BRANCH_PIPE_LENGTH = 40
FILLET_RADIUS = 2
CHAMFER_SIZE = 1
SEAL_POCKET_RADIUS = 3
SEAL_POCKET_DEPTH = 4
BOSS_WIDTH = 12
BOSS_HEIGHT = 8
BOSS_THICKNESS = 5
main_pipe = s3d.at(s3d.cylinder("main pipe", 2 * MAIN_PIPE_RADIUS, 2 * MAIN_PIPE_LENGTH), ry=90, x=-MAIN_PIPE_LENGTH-2.5, z=5)
branch_pipe = s3d.at(s3d.cylinder("branch pipe", 2 * BRANCH_PIPE_RADIUS, 2 * BRANCH_PIPE_LENGTH), rx=-90, x=-2.5, y=-BRANCH_PIPE_LENGTH, z=5)
blend = s3d.at(s3d.sphere("blend sphere", 2 * FILLET_RADIUS), x=-2.5, z=5)
s3d.join(main_pipe, branch_pipe, blend)
boss = s3d.at(s3d.box("boss", BOSS_THICKNESS, BOSS_WIDTH, BOSS_HEIGHT), x=MAIN_PIPE_LENGTH + BOSS_THICKNESS / 2 - 2.5, z=5 - BOSS_HEIGHT / 2)
s3d.join(main_pipe, boss)
s3d.chamfer(main_pipe, CHAMFER_SIZE, edges=["main pipe.top", "main pipe.bottom"], angle=30)
pocket_tool = s3d.at(s3d.cylinder("pocket cutter", 2 * SEAL_POCKET_RADIUS, SEAL_POCKET_DEPTH + CHAMFER_SIZE), rx=-90, x=-2.5, y=BRANCH_PIPE_LENGTH - (SEAL_POCKET_DEPTH + CHAMFER_SIZE) / 2, z=5)
s3d.cut(main_pipe, pocket_tool)
