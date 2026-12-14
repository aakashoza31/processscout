import sand3d as s3d
import math

BLOCK_LEN = 80.0
BLOCK_W = 50.0
BLOCK_H = 40.0
WALL_THICK = 3.0
CHANNEL_ANGLE = 60.0
CHANNEL_DEPTH = 15.0
FILLET_R = 2.0
MOUNT_HOLE_D = 5.0
MOUNT_SPACING = 30.0

channel_top_w = 2.0 * CHANNEL_DEPTH * math.tan(math.radians(CHANNEL_ANGLE / 2.0))
block = s3d.box("Part", BLOCK_LEN, BLOCK_W, BLOCK_H)
channel_profile = s3d.poly([(-channel_top_w / 2.0, 0.0), (0.0, -CHANNEL_DEPTH), (channel_top_w / 2.0, 0.0)])
channel = s3d.extrude("Channel cutter", channel_profile, BLOCK_LEN + 4.0 * FILLET_R, both=True, on=s3d.Frame((0, 0, BLOCK_H / 2.0), normal=(1, 0, 0), up=(0, 0, 1)))
s3d.cut(block, channel)
s3d.fillet(block, FILLET_R, edges="side")
s3d.hole(block, MOUNT_HOLE_D, on=s3d.grid(2, 1, MOUNT_SPACING))