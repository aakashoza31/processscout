import sand3d as s3d

HUB_OUTER_DIAMETER = 80.0
HUB_INNER_DIAMETER = 40.0
HUB_WIDTH = 20.0
GROOVE_WIDTH = 6.0
GROOVE_DEPTH = 4.0
CHAMFER_DISTANCE = 1.0
MOUNTING_HOLE_DIAMETER = 5.0
MOUNTING_HOLE_SPACING = 30.0
RIB_HEIGHT = 6.0
RIB_THICKNESS = 3.0
RIB_OFFSET = 2.0

hub = s3d.tube("hub", HUB_OUTER_DIAMETER, HUB_INNER_DIAMETER, HUB_WIDTH)
groove = s3d.at(s3d.tube("groove cutter", HUB_OUTER_DIAMETER + 2, HUB_OUTER_DIAMETER - GROOVE_WIDTH, GROOVE_DEPTH), z=HUB_WIDTH - GROOVE_DEPTH / 2)
s3d.cut(hub, groove)
s3d.chamfer(hub, CHAMFER_DISTANCE, edges="top", angle=30)
rib_x = HUB_OUTER_DIAMETER / 2 + RIB_THICKNESS / 2
rib_positive = s3d.at(s3d.box("positive rib", RIB_HEIGHT, RIB_THICKNESS, RIB_THICKNESS), x=rib_x, z=HUB_WIDTH / 2 + RIB_OFFSET + RIB_THICKNESS / 2)
rib_negative = s3d.at(s3d.box("negative rib", RIB_HEIGHT, RIB_THICKNESS, RIB_THICKNESS), x=-rib_x, z=HUB_WIDTH / 2 - RIB_OFFSET + RIB_THICKNESS / 2)
s3d.join(hub, rib_positive, rib_negative)