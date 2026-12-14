import sand3d as s3d
import math

CHANNEL_LEN = 100.0
CHANNEL_W = 40.0
CHANNEL_H = 30.0
WALL_T = 2.0
HALFROUND_R = (CHANNEL_W / 2.0) - WALL_T
CHAMFER_ANGLE_DEG = 30.0
CHAMFER_DIST = WALL_T * math.tan(math.radians(CHAMFER_ANGLE_DEG))
HOLE_DIA = 5.0
HOLE_SPACING = 20.0
INNER_LEN = CHANNEL_LEN - 2.0 * WALL_T
INNER_W = CHANNEL_W - 2.0 * WALL_T
INNER_H = CHANNEL_H - 2.0 * WALL_T
CUTTER_EXTRA = WALL_T
HOLE_CUTTER_LEN = CHANNEL_W + 2.0 * CUTTER_EXTRA
HALFROUND_CYL_LEN = CHANNEL_LEN + 2.0 * CUTTER_EXTRA

channel = s3d.box("Channel", CHANNEL_LEN, CHANNEL_W, CHANNEL_H)
s3d.chamfer(channel, CHAMFER_DIST, edges="top", angle=CHAMFER_ANGLE_DEG)
inner_box = s3d.at(s3d.box("Inner cavity", INNER_LEN, INNER_W, INNER_H), z=WALL_T)
s3d.cut(channel, inner_box)
halfround_cutter = s3d.at(s3d.cylinder("Half-round interior cutter", 2.0 * HALFROUND_R, HALFROUND_CYL_LEN), y=0, z=CHANNEL_H - WALL_T - HALFROUND_R, ry=90)
s3d.cut(channel, halfround_cutter)
hole_frames = [s3d.Frame((-CHANNEL_LEN / 2.0 + HOLE_SPACING, CHANNEL_W / 2.0, CHANNEL_H / 4.0), normal=(0, 1, 0)), s3d.Frame((CHANNEL_LEN / 2.0 - HOLE_SPACING, CHANNEL_W / 2.0, CHANNEL_H / 4.0), normal=(0, 1, 0))]
s3d.hole(channel, HOLE_DIA, on=hole_frames)