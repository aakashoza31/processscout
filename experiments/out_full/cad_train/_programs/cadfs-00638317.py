import sand3d as s3d

LENGTH = 30.0
WIDTH = 15.0
HEIGHT = 10.0
CHANNEL_RADIUS = 6.25
UPPER_CHANNEL_CENTER_Z = 12.97
LOWER_CHANNEL_CENTER_Z = -2.97

part = s3d.box("Part", LENGTH, WIDTH, HEIGHT)
upper_channel = s3d.at(s3d.cylinder("Upper channel tool", CHANNEL_RADIUS * 2, LENGTH + 2.0), x=-(LENGTH + 2.0) / 2, y=0, z=UPPER_CHANNEL_CENTER_Z, ry=90)
lower_channel = s3d.at(s3d.cylinder("Lower channel tool", CHANNEL_RADIUS * 2, LENGTH + 2.0), x=-(LENGTH + 2.0) / 2, y=0, z=LOWER_CHANNEL_CENTER_Z, ry=90)
s3d.cut(part, upper_channel, lower_channel)