import sand3d as s3d
import math

CHUTE_LEN = 100.0
CHUTE_WIDTH = 30.0
CHUTE_HEIGHT = 40.0
WALL_THK = 2.0
SHOULDER_H = 8.0
RIB_THK = 2.0
RIB_H = 10.0
CHAMFER_SZ = 0.5
HOLE_DIA = 5.0
HOLE_SPACING = 25.0

channel = s3d.at(s3d.box("channel", CHUTE_LEN, WALL_THK, CHUTE_HEIGHT), y=-(CHUTE_WIDTH / 2 - WALL_THK / 2))
right_wall = s3d.at(s3d.box("right_wall", CHUTE_LEN, WALL_THK, CHUTE_HEIGHT), y=CHUTE_WIDTH / 2 - WALL_THK / 2)
bottom = s3d.at(s3d.box("bottom", CHUTE_LEN, CHUTE_WIDTH - 2 * WALL_THK, WALL_THK), z=WALL_THK / 2)
s3d.join(channel, right_wall, bottom)
flange = s3d.at(s3d.box("flange", CHUTE_LEN, CHUTE_WIDTH, SHOULDER_H), z=CHUTE_HEIGHT)
s3d.join(channel, flange)
rib_y = CHUTE_WIDTH / 2 - WALL_THK - RIB_THK / 2
rib_left = s3d.at(s3d.box("rib_left", CHUTE_LEN, RIB_THK, RIB_H), y=-rib_y, z=WALL_THK + RIB_H / 2)
rib_right = s3d.at(s3d.box("rib_right", CHUTE_LEN, RIB_THK, RIB_H), y=rib_y, z=WALL_THK + RIB_H / 2)
s3d.join(channel, rib_left, rib_right)
s3d.hole(channel, HOLE_DIA, depth=CHUTE_WIDTH + 2 * WALL_THK, on=s3d.grid(4, 1, HOLE_SPACING).turn(rx=90).move(z=CHUTE_HEIGHT / 2))
s3d.chamfer(channel, CHAMFER_SZ, angle=45)