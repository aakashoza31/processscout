import sand3d as s3d

CHANNEL_HEIGHT = 60.0
FLANGE_WIDTH = 30.0
WEB_THICKNESS = 8.0
FLANGE_THICKNESS = 10.0
LENGTH = 80.0
KEYWAY_WIDTH = 6.0
KEYWAY_DEPTH = 6.0
CHAMFER_DISTANCE = 2.0
HOLE_DIAMETER = 4.0
HOLE_OFFSET = 12.0
RIB_WIDTH = WEB_THICKNESS / 2
RIB_HEIGHT = 12.0
RIB_THICKNESS = 4.0
RIB_CENTER_Z = LENGTH / 2

profile = s3d.poly([
    (-19, -30), (-19, 30), (-11, 30), (19, 30),
    (19, 20), (-11, 20), (-11, -20), (19, -20), (19, -30)
], chamfer=CHAMFER_DISTANCE)
channel = s3d.extrude("channel", profile, LENGTH)
side_holes = [
    s3d.Frame((0, -25, HOLE_OFFSET), normal=(1, 0, 0)),
    s3d.Frame((0, 25, HOLE_OFFSET), normal=(1, 0, 0)),
]
s3d.hole(channel, HOLE_DIAMETER, on=side_holes)
rib = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT), x=-13, y=-30, z=RIB_CENTER_Z - RIB_HEIGHT / 2)
s3d.join(channel, rib)
