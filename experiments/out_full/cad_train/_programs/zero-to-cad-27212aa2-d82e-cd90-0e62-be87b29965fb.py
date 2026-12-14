import sand3d as s3d

CHANNEL_WIDTH = 80
CHANNEL_LENGTH = 100
BASE_THICKNESS = 10
CHANNEL_HEIGHT = 50
WALL_THICKNESS = 8
FILLET_RADIUS = 2
THROUGH_HOLE_DIA = 12
MOUNT_HOLE_DIA = 5
MOUNT_HOLE_OFFSET = 10
VENT_CYL_DIA = 6
VENT_CYL_DEPTH = 5

channel = s3d.extrude("Channel", s3d.poly([(-30, -40), (30, -40), (30, 40), (-30, 40), (-30, 32), (15, 32), (15, -32), (-30, -32)]), CHANNEL_LENGTH)
channel = s3d.transform(channel, x=-CHANNEL_LENGTH / 2, z=CHANNEL_HEIGHT / 2 + BASE_THICKNESS / 2, ry=90)
s3d.fillet(channel, FILLET_RADIUS, edges="all")
s3d.hole(channel, THROUGH_HOLE_DIA, on=s3d.Frame((0, 0, 15)))
s3d.hole(channel, MOUNT_HOLE_DIA, on=[s3d.Frame((10, 30, 15)), s3d.Frame((90, 30, 15)), s3d.Frame((10, -30, 15)), s3d.Frame((90, -30, 15))])