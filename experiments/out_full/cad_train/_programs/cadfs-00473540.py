import sand3d as s3d

WIDTH = 8
LENGTH = 100
HEIGHT = 4
WALL = 2

bar = s3d.extrude("bar", s3d.rect(WIDTH, LENGTH), HEIGHT)
channel = s3d.extrude("channel", s3d.rect(WIDTH - 2 * WALL, LENGTH), HEIGHT - WALL)
s3d.at(channel, z=WALL)
s3d.cut(bar, channel)