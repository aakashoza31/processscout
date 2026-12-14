import sand3d as s3d

OUTER_DIAMETER = 80.0
THICKNESS = 12.0
HUB_DIAMETER = 30.0
CLEARANCE_DIAMETER = 20.0
GROOVE_DEPTH = 0.5
FILLET_RADIUS = 1.2
KEYWAY_WIDTH = 5.0
KEYWAY_DEPTH = 6.0
MOUNT_HOLE_DIAMETER = 4.0
RIB_WIDTH = 2.0
RIB_HEIGHT = 3.0
RIB_COUNT = 4

part = s3d.cylinder("Part", OUTER_DIAMETER, THICKNESS)
s3d.hole(part, CLEARANCE_DIAMETER)
keyway = s3d.box("keyway cutter", KEYWAY_WIDTH, KEYWAY_DEPTH, THICKNESS + THICKNESS / 5)
s3d.cut(part, s3d.at(keyway, x=HUB_DIAMETER / 2 - KEYWAY_DEPTH / 2, z=-THICKNESS / 10))
s3d.hole(part, MOUNT_HOLE_DIAMETER, on=s3d.ring(RIB_COUNT, HUB_DIAMETER / 2))
pockets = s3d.box("rib pocket cutters", RIB_WIDTH, RIB_HEIGHT, THICKNESS / 2)
s3d.cut(part, s3d.at(pockets, on=s3d.ring(RIB_COUNT, HUB_DIAMETER / 2 - RIB_WIDTH / 2)))
s3d.fillet(part, FILLET_RADIUS, edges="top")
s3d.chamfer(part, GROOVE_DEPTH, edges="bottom")