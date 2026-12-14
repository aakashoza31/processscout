import sand3d as s3d

BASE_RADIUS = 8.0
HANDLE_LENGTH = 80.0
TOP_WIDTH = 30.0
TOP_THICKNESS = 15.0
CORNER_FILLET = 3.0
TOP_EDGE_FILLET = 0.5
CHANNEL_WIDTH = 6.0
CHANNEL_HEIGHT = 4.0
MOUNT_HOLE_DIA = 5.0
MOUNT_HOLE_SPACING = 20.0

channel_center_x = TOP_WIDTH / 2 - CHANNEL_WIDTH / 2 - 2
handle = s3d.loft("Handle", s3d.circle(BASE_RADIUS * 2), s3d.at(s3d.rect(TOP_WIDTH, TOP_THICKNESS, r=CORNER_FILLET), z=HANDLE_LENGTH))
channel = s3d.at(s3d.box("channel_tool", CHANNEL_WIDTH, CHANNEL_HEIGHT, HANDLE_LENGTH + 2 * BASE_RADIUS), x=channel_center_x, z=-BASE_RADIUS)
handle = s3d.cut(handle, channel)
s3d.hole(handle, MOUNT_HOLE_DIA, depth=HANDLE_LENGTH + 2 * BASE_RADIUS, on=s3d.grid(2, 1, MOUNT_HOLE_SPACING))
s3d.chamfer(handle, TOP_EDGE_FILLET, edges="end", angle=30)