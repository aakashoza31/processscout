import sand3d as s3d

RAIL_LENGTH = 100
RAIL_WIDTH = 30
RAIL_HEIGHT = 15
WALL_THICKNESS = 2
NOTCH_DEPTH = 3
NOTCH_HEIGHT = 4
FLANGE_HEIGHT = 5
CHANNEL_WIDTH = 8
CHANNEL_DEPTH = 4
MOUNT_HOLE_DIAMETER = 5
MOUNT_COUNTERBORE_DIAMETER = 10
MOUNT_COUNTERBORE_DEPTH = 6
CHAMFER_DISTANCE = 0.5

rail = s3d.extrude("rail", s3d.poly([(-15, -7.5), (15, -7.5), (15, 7.5), (3, 7.5), (0, 3.5), (-3, 7.5), (-15, 7.5)]), RAIL_LENGTH)
channel = s3d.at(s3d.box("channel_cutter", CHANNEL_WIDTH, RAIL_LENGTH, CHANNEL_DEPTH + WALL_THICKNESS), x=0, y=42.5, z=13)
s3d.cut(rail, channel)
s3d.chamfer(rail, CHAMFER_DISTANCE, edges="side")