import sand3d as s3d

HUB_RADIUS = 12.0
HUB_THICKNESS = 8.0
PLATE_RADIUS = 45.0
PLATE_THICKNESS = 4.0
BLADE_ROOT_RADIUS = HUB_RADIUS + 2.0
BLADE_TIP_RADIUS = PLATE_RADIUS - 5.0
BLADE_HEIGHT = 12.0
BLADE_THICKNESS = 3.0
MID_ARC_FACTOR = 1.2
SPLIT_GAP = 1.5
CHAMFER_SIZE = 0.5

part = s3d.cylinder("Part", PLATE_RADIUS * 2, PLATE_THICKNESS)
hub = s3d.at(s3d.cylinder("hub", HUB_RADIUS * 2, HUB_THICKNESS), z=0)
s3d.join(part, hub)
s3d.cut(part, s3d.at(s3d.box("split", SPLIT_GAP, PLATE_RADIUS * 2, PLATE_THICKNESS + 0.2), z=0))
s3d.chamfer(part, CHAMFER_SIZE, edges="cut")