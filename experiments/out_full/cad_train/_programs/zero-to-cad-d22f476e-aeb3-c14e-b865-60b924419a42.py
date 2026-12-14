import sand3d as s3d

LENGTH = 80.0
CHANNEL_HEIGHT = 60.0
WEB_THICKNESS = 8.0
FLANGE_WIDTH = 12.0
FLANGE_THICKNESS = 10.0
POCKET_WIDTH = 30.0
POCKET_LENGTH = 40.0
POCKET_DEPTH = 6.0
THREAD_HOLE_DIAMETER = 6.0
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_SPACING = 30.0
MOUNT_HOLE_EDGE_OFFSET = 5.0
CHAMFER_DISTANCE = 1.0

channel = s3d.box("Channel", WEB_THICKNESS, CHANNEL_HEIGHT, LENGTH)
top_y = CHANNEL_HEIGHT / 2 - FLANGE_THICKNESS / 2
flange_x = WEB_THICKNESS / 2 + FLANGE_WIDTH / 2
flanges = s3d.at(s3d.box("Flange", FLANGE_WIDTH, FLANGE_THICKNESS, LENGTH), x=flange_x, on=s3d.grid(1, 2, 0, CHANNEL_HEIGHT - FLANGE_THICKNESS))
s3d.join(channel, flanges)
s3d.transform(channel, x=-FLANGE_WIDTH / 2)
pocket_tool = s3d.at(s3d.box("Pocket cutter", POCKET_DEPTH + 2.0, POCKET_WIDTH, POCKET_LENGTH), x=-WEB_THICKNESS/2 - FLANGE_WIDTH/2 + POCKET_DEPTH/2, z=LENGTH/2 - POCKET_LENGTH/2)
s3d.cut(channel, pocket_tool)
thread_tool = s3d.at(s3d.cylinder("Thread cutter", THREAD_HOLE_DIAMETER, WEB_THICKNESS + 2.0), x=-WEB_THICKNESS/2-FLANGE_WIDTH/2-1.0, y=0, z=LENGTH/2, ry=90)
s3d.cut(channel, thread_tool)
mount_x = WEB_THICKNESS/2 - FLANGE_WIDTH/2 - 1.0
mount_tool = s3d.at(s3d.cylinder("Mount cutter", MOUNT_HOLE_DIAMETER, FLANGE_WIDTH + 2.0), x=mount_x, z=MOUNT_HOLE_EDGE_OFFSET, ry=90)
mount_pair = [mount_tool, s3d.at(s3d.copy(mount_tool), z=MOUNT_HOLE_EDGE_OFFSET + MOUNT_HOLE_SPACING)]
mount_tools = mount_pair + [s3d.at(s3d.copy(tool), y=top_y) for tool in mount_pair]
s3d.cut(channel, mount_tools)
s3d.chamfer(channel, CHAMFER_DISTANCE, edges="all")