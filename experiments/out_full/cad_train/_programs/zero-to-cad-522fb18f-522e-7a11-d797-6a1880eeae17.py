import sand3d as s3d

HUB_DIAMETER = 80.0
HUB_LENGTH = 40.0
HUB_SHANK_DIAMETER = 30.0
POCKET_DIAMETER = 20.0
POCKET_DEPTH = 10.0
TAB_THICKNESS = 8.0
TAB_HEIGHT = 12.0
NUM_TABS = 6
CHAMFER_SIZE = 2.0

hub = s3d.cylinder("hub", HUB_DIAMETER, HUB_LENGTH)
s3d.hole(hub, HUB_SHANK_DIAMETER)
pocket_center_radius = HUB_DIAMETER / 2.0 - POCKET_DEPTH - POCKET_DIAMETER / 2.0
pocket_tool = s3d.cylinder("pocket", POCKET_DIAMETER, POCKET_DEPTH)
pocket_tool = s3d.at(pocket_tool, x=pocket_center_radius, z=(HUB_LENGTH - POCKET_DEPTH) / 2)
s3d.cut(hub, pocket_tool)
tabs = s3d.at(s3d.cylinder("tab", TAB_THICKNESS, TAB_HEIGHT), on=s3d.ring(NUM_TABS, HUB_DIAMETER / 2.0 - TAB_THICKNESS / 2.0), z=(HUB_LENGTH - TAB_HEIGHT) / 2)
s3d.join(hub, tabs)