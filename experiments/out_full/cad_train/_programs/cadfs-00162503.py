import sand3d as s3d
import math

BOTTOM_WIDTH = 114.3
BOTTOM_DEPTH = 101.6
TOP_WIDTH = 88.9
TOP_DEPTH = 76.2
LOFT_HEIGHT = 25.4
CHANNEL_WIDTH = 63.5
CHANNEL_LENGTH = 192.28
CHANNEL_DEPTH = 19.05

body = s3d.extrude("LoftedBody", s3d.rect(BOTTOM_WIDTH, BOTTOM_DEPTH), LOFT_HEIGHT, taper=math.degrees(math.atan((BOTTOM_WIDTH - TOP_WIDTH) / (2 * LOFT_HEIGHT))))
channel = s3d.extrude("ChannelTool", s3d.rect(CHANNEL_WIDTH, CHANNEL_LENGTH), CHANNEL_DEPTH)
channel = s3d.at(channel, z=LOFT_HEIGHT - CHANNEL_DEPTH)
s3d.cut(body, channel)