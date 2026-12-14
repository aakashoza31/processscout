import sand3d as s3d

OUTER_DIAMETER = 80
INNER_DIAMETER = 50
COLLAR_LENGTH = 40
RIB_HEIGHT = 5
RIB_WIDTH = 10
KEYWAY_WIDTH = 8
KEYWAY_DEPTH = 6
CHAMFER_DISTANCE = 2
MOUNT_HOLE_DIAMETER = 5
END_HOLE_DIAMETER = 6

outer_radius = OUTER_DIAMETER / 2
inner_radius = INNER_DIAMETER / 2
rib_start = (COLLAR_LENGTH - RIB_WIDTH) / 2
collar = s3d.revolve("Collar", [(outer_radius, 0), (outer_radius, COLLAR_LENGTH), (inner_radius, COLLAR_LENGTH), (inner_radius, rib_start + RIB_WIDTH), (inner_radius + RIB_HEIGHT, rib_start + RIB_WIDTH), (inner_radius + RIB_HEIGHT, rib_start), (inner_radius, rib_start), (inner_radius, 0)])
keyway = s3d.box("Keyway cutter", KEYWAY_DEPTH, COLLAR_LENGTH, KEYWAY_WIDTH)
keyway = s3d.at(keyway, x=outer_radius - KEYWAY_DEPTH / 2, z=(COLLAR_LENGTH - KEYWAY_WIDTH) / 2)
s3d.cut(collar, keyway)
s3d.chamfer(collar, CHAMFER_DISTANCE, edges="top bottom")
s3d.transform(collar, y=COLLAR_LENGTH / 2, rx=90)