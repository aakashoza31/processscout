import sand3d as s3d
PLATE_WIDTH = 70.0
PLATE_DEPTH = 70.0
PLATE_THICKNESS = 5.0
CONE_HEIGHT = 30.0
CONE_BASE_RADIUS = 15.0
CONE_TOP_RADIUS = 2.0
MOUNTING_HOLE_DIAMETER = 6.0
CHAMFER_SIZE = 0.8
RIB_WIDTH = 5.0
RIB_SPACING = 15.0
RIB_COUNT = 3
RIB_LENGTH = PLATE_DEPTH - 2 * RIB_SPACING
plate = s3d.at(s3d.box("plate", PLATE_WIDTH, PLATE_DEPTH, PLATE_THICKNESS), z=1)
rib = s3d.box("rib", RIB_WIDTH, RIB_LENGTH, PLATE_THICKNESS)
ribs = [s3d.at(s3d.copy(rib), x=-(PLATE_WIDTH / 2) + RIB_SPACING + RIB_WIDTH / 2, z=0), s3d.at(rib, x=(PLATE_WIDTH / 2) - RIB_SPACING - RIB_WIDTH / 2, z=0)]
s3d.join(plate, ribs)
cone = s3d.at(s3d.cone("side cone", 2 * CONE_TOP_RADIUS, CONE_HEIGHT, d2=2 * CONE_BASE_RADIUS), z=4, rx=-90)
s3d.join(plate, cone)
s3d.hole(plate, MOUNTING_HOLE_DIAMETER)
s3d.chamfer(plate, CHAMFER_SIZE, edges="side", angle=30)