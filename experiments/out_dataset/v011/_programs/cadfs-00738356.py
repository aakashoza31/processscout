import sand3d as s3d
import math

MAIN_RADIUS = 50.8
MAIN_HEIGHT = 177.8
WALL = 6.35
BRANCH_RADIUS = 25.4

branch_start = (0.0, 0.0, 61.32)
branch_end = (95.7, 0.0, 157.02)
branch_dx = branch_end[0] - branch_start[0]
branch_dz = branch_end[2] - branch_start[2]
branch_length = math.sqrt(branch_dx**2 + branch_dz**2)
branch_angle = math.degrees(math.atan2(branch_dx, branch_dz))
main = s3d.cylinder("main tube outer", 2 * MAIN_RADIUS, MAIN_HEIGHT)
branch = s3d.at(s3d.cylinder("branch outer", 2 * BRANCH_RADIUS, branch_length), x=branch_start[0], y=branch_start[1], z=branch_start[2], ry=branch_angle)
s3d.join(main, branch)
s3d.hole(main, 2 * (MAIN_RADIUS - WALL), depth=MAIN_HEIGHT + 2 * WALL, on=s3d.Frame((0, 0, MAIN_HEIGHT + WALL)))
branch_bore = s3d.at(s3d.cylinder("branch bore tool", 2 * (BRANCH_RADIUS - WALL), branch_length + 2 * WALL), x=branch_start[0] - math.sqrt(2) * WALL / 2, y=branch_start[1], z=branch_start[2] - math.sqrt(2) * WALL / 2, ry=branch_angle)
s3d.cut(main, branch_bore)