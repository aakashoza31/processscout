import sand3d as s3d

OUTER_RADIUS = 30.0
PART_LENGTH = 80.0
WALL_THICKNESS = 5.0
CHANNEL_RADIUS = 10.0
VENT_WIDTH = 12.0
VENT_HEIGHT = 15.0
VENT_DEPTH = 4.0
MOUNT_HOLE_DIAMETER = 6.0
MOUNT_HOLE_OFFSET = 12.0
CHAMFER_DISTANCE = 1.0

outer = s3d.cylinder("outer", OUTER_RADIUS * 2, PART_LENGTH)
inner_tool = s3d.at(s3d.cylinder("inner cutter", (OUTER_RADIUS - WALL_THICKNESS) * 2, PART_LENGTH + WALL_THICKNESS), z=-WALL_THICKNESS / 2)
s3d.cut(outer, inner_tool)
vent = s3d.at(s3d.box("vent cutter", VENT_DEPTH, VENT_WIDTH, VENT_HEIGHT), x=OUTER_RADIUS - VENT_DEPTH / 2, z=PART_LENGTH / 2 - VENT_HEIGHT / 2)
s3d.cut(outer, vent)
s3d.chamfer(outer, CHAMFER_DISTANCE, edges=["vent cutter.side"])
