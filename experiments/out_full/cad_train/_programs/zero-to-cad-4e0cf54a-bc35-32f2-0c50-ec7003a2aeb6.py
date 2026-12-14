import sand3d as s3d
import math

R_MAIN = 10.0
T_WALL = 3.0
R_OUTER = R_MAIN + T_WALL
L_MAIN = 80.0
L_BRANCH = 40.0
BOSS_RADIUS = 6.0
BOSS_HEIGHT = 8.0
THROUGH_HOLE_DIAMETER = 4.0
MOUNT_HOLE_DIAMETER = 6.0
MOUNT_OFFSET = R_OUTER + 2.0
CHAMFER_SIZE = 1.0

main = s3d.extrude("main body", s3d.circle(2 * R_OUTER), 2 * L_MAIN, both=True)
branch = s3d.at(s3d.extrude("branch body", s3d.circle(2 * R_OUTER), 2 * L_BRANCH, both=True), ry=90)
s3d.join(main, branch)
boss = s3d.at(s3d.extrude("boss", s3d.circle(2 * BOSS_RADIUS), BOSS_HEIGHT, both=True), x=L_BRANCH / 2 + BOSS_HEIGHT, ry=90)
s3d.join(main, boss)
s3d.hole(main, THROUGH_HOLE_DIAMETER)
s3d.hole(main, MOUNT_HOLE_DIAMETER, on=[s3d.Frame((0,0,MOUNT_OFFSET),(1,0,0)), s3d.Frame((0,0,-MOUNT_OFFSET),(1,0,0))])
s3d.chamfer(main, CHAMFER_SIZE)