import sand3d as s3d
import math

BLOCK_WIDTH = 50
BLOCK_DEPTH = 50
BLOCK_HEIGHT = 30
PROFILE_RADIUS = 10
CHANNEL_SEGMENTS = 48

block = s3d.box("Block", BLOCK_WIDTH, BLOCK_DEPTH, BLOCK_HEIGHT)
channel_length = math.sqrt(40 ** 2 + 40 ** 2)
channel = s3d.cylinder("Lofted channel cutter", 2 * PROFILE_RADIUS, channel_length)
channel = s3d.at(channel, x=5, y=5, z=BLOCK_HEIGHT + PROFILE_RADIUS * 0.35, rx=90, rz=-45)
s3d.cut(block, channel)