import sand3d as s3d
import math

RADIUS = 6.0
VERTICAL_LENGTH = 35.0
BRANCH_LENGTH = 25.0
LEFT_X = -6.05
RIGHT_X = 6.12
TOP_Z = 35.07
RIGHT_BOTTOM_Z = 22.89

slope = (RIGHT_BOTTOM_Z - TOP_Z) / (RIGHT_X - LEFT_X)
x_shift = (RADIUS + (RIGHT_X + BRANCH_LENGTH / math.sqrt(2) + RADIUS / math.sqrt(2))) / 2
body = s3d.cylinder("body", 2 * RADIUS, VERTICAL_LENGTH)
body = s3d.at(body, x=x_shift, z=0)
cut_x_min = LEFT_X - RADIUS
cut_x_max = RIGHT_X + RADIUS
cut_z_top = TOP_Z + 2 * RADIUS
cutter = s3d.extrude("sloping_cut", s3d.poly([(cut_x_min, TOP_Z + slope * (cut_x_min - LEFT_X)), (cut_x_max, TOP_Z + slope * (cut_x_max - LEFT_X)), (cut_x_max, cut_z_top), (cut_x_min, cut_z_top)]), 4 * RADIUS)
cutter = s3d.at(cutter, x=x_shift, y=RADIUS, rx=90)
body = s3d.cut(body, cutter)
mid_x = (LEFT_X + RIGHT_X) / 2
mid_z = TOP_Z + slope * (mid_x - LEFT_X)
branch = s3d.cylinder("branch", 2 * RADIUS, BRANCH_LENGTH)
branch = s3d.at(branch, x=mid_x + x_shift, y=0, z=mid_z, ry=-45)
body = s3d.join(body, branch)