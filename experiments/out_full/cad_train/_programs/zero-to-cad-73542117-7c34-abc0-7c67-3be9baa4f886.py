import sand3d as s3d

CHANNEL_LENGTH = 80.0
CHANNEL_WIDTH = 40.0
CHANNEL_HEIGHT = 30.0
WALL_THICKNESS = 2.0
POCKET_WIDTH = 12.0
POCKET_DEPTH = 4.0
POCKET_HEIGHT = 30.0
ENTRY_CHAMFER = 1.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 25.0

channel = s3d.at(s3d.box("channel", CHANNEL_WIDTH, CHANNEL_LENGTH, CHANNEL_HEIGHT), z=3.0)
interior_cut = s3d.at(s3d.box("interior_cut", CHANNEL_WIDTH - WALL_THICKNESS, CHANNEL_LENGTH, CHANNEL_HEIGHT - WALL_THICKNESS), x=WALL_THICKNESS / 2, z=3.0 + WALL_THICKNESS / 2)
s3d.cut(channel, interior_cut)
rib = s3d.at(s3d.box("rib", WALL_THICKNESS, RIB_HEIGHT, RIB_WIDTH), x=-CHANNEL_WIDTH / 2 + WALL_THICKNESS / 2, y=RIB_HEIGHT / 2, z=0)
s3d.join(channel, rib)
chamfer_profile = s3d.poly([(-CHANNEL_WIDTH / 2, CHANNEL_HEIGHT - ENTRY_CHAMFER + 3.0), (-CHANNEL_WIDTH / 2, CHANNEL_HEIGHT + 3.0), (-CHANNEL_WIDTH / 2 + ENTRY_CHAMFER, CHANNEL_HEIGHT - ENTRY_CHAMFER + 3.0)])
chamfer_tool = s3d.at(s3d.extrude("entry_chamfer", chamfer_profile, CHANNEL_LENGTH), rx=90, y=0)
s3d.cut(channel, chamfer_tool)