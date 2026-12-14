import sand3d as s3d
PLATE_LENGTH = 112.5
PLATE_WIDTH = 29
PLATE_DEPTH = 9.75
CHANNEL_DEPTH = 3.32
GROOVE_DEPTH = 1.25
HOLE_DIAMETER = 2
plate = s3d.box("Part", PLATE_LENGTH, PLATE_WIDTH, PLATE_DEPTH)
channel = s3d.extrude("channel tool", s3d.rect(90.5, 21.2), CHANNEL_DEPTH)
channel = s3d.at(channel, x=-12.0, y=0, z=PLATE_DEPTH-CHANNEL_DEPTH)
channel_end = s3d.at(s3d.cylinder("channel end", 21.2, CHANNEL_DEPTH), x=33.25, y=0, z=PLATE_DEPTH-CHANNEL_DEPTH)
s3d.cut(plate, channel, channel_end)
groove_tool = s3d.extrude("groove", s3d.rect(15, 1.4), GROOVE_DEPTH)
grooves = [s3d.at(s3d.copy(groove_tool), x=48.75, y=-0.8, z=PLATE_DEPTH-GROOVE_DEPTH), s3d.at(s3d.copy(groove_tool), x=48.75, y=-2.2, z=PLATE_DEPTH-GROOVE_DEPTH), s3d.at(s3d.copy(groove_tool), x=48.75, y=-3.8, z=PLATE_DEPTH-GROOVE_DEPTH), s3d.at(groove_tool, x=48.75, y=-5.2, z=PLATE_DEPTH-GROOVE_DEPTH)]
s3d.cut(plate, grooves)
s3d.hole(plate, HOLE_DIAMETER, depth=3.32, on=[s3d.Frame((41.25, 9.75, PLATE_DEPTH)), s3d.Frame((41.25, -9.75, PLATE_DEPTH))])
s3d.chamfer(plate, 0.5)