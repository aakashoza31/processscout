import sand3d as s3d

ROD_LENGTH = 80.0
ROD_DIAMETER = 30.0
CHANNEL_WIDTH = 12.0
CHANNEL_DEPTH = 10.0
SET_SCREW_HOLE_DIAMETER = 4.0
CHAMFER_DISTANCE = 1.0

rod = s3d.cylinder("Rod", ROD_DIAMETER, ROD_LENGTH)
channel_box = s3d.at(s3d.box("Channel rectangle", ROD_LENGTH, CHANNEL_WIDTH, CHANNEL_DEPTH), x=ROD_LENGTH / 2, y=ROD_DIAMETER / 2 - CHANNEL_DEPTH - CHANNEL_WIDTH / 2, z=-CHANNEL_DEPTH / 2)
channel_round = s3d.at(s3d.cylinder("Channel round", CHANNEL_WIDTH, ROD_LENGTH), x=0, y=ROD_DIAMETER / 2 - CHANNEL_DEPTH, z=0, ry=90)
s3d.cut(rod, channel_box, channel_round)
s3d.hole(rod, SET_SCREW_HOLE_DIAMETER, on=s3d.Frame((0, 0, ROD_LENGTH * 0.25), normal=(1, 0, 0)))
s3d.chamfer(rod, CHAMFER_DISTANCE, angle=30)