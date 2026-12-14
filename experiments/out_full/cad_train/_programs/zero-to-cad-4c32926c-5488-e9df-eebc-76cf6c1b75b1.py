import sand3d as s3d

BLOCK_LENGTH = 80.0
BLOCK_WIDTH = 40.0
BLOCK_HEIGHT = 15.0
CHANNEL_DEPTH = 5.0
CHANNEL_WIDTH = 4.0
FILLET_RADIUS = 0.5
MOUNT_HOLE_DIA = 5.0
MOUNT_EDGE_OFFSET = 5.0
INLET_DIA = 6.0
OUTLET_DIA = 6.0
CLEARANCE = 2.0
NUM_PASSES = 3

base = s3d.extrude("base", s3d.rect(BLOCK_LENGTH, BLOCK_WIDTH, r=FILLET_RADIUS), BLOCK_HEIGHT)
slot_length = BLOCK_LENGTH - 2 * MOUNT_EDGE_OFFSET
first_y = -BLOCK_WIDTH / 2 + MOUNT_EDGE_OFFSET + CHANNEL_WIDTH / 2
pitch = CHANNEL_WIDTH + CLEARANCE
channel_tool = s3d.extrude("channels", s3d.rect(slot_length, CHANNEL_WIDTH), CHANNEL_DEPTH + CLEARANCE)
channel_tool = s3d.at(channel_tool, z=BLOCK_HEIGHT / 2)
s3d.cut(base, s3d.at(channel_tool, on=s3d.grid(NUM_PASSES, 1, pitch).move(y=first_y + pitch)))
inlet_z = first_y + BLOCK_HEIGHT / 2
outlet_z = first_y + 2 * pitch + BLOCK_HEIGHT / 2
side_tool = s3d.cylinder("side holes", INLET_DIA, BLOCK_WIDTH + CLEARANCE)
side_tool = s3d.at(side_tool, rx=90, z=inlet_z)
s3d.cut(base, side_tool, s3d.at(s3d.copy(side_tool), z=outlet_z))
s3d.hole(base, MOUNT_HOLE_DIA, on=s3d.grid(2, 2, BLOCK_LENGTH - 2 * MOUNT_EDGE_OFFSET, BLOCK_WIDTH - 2 * MOUNT_EDGE_OFFSET))