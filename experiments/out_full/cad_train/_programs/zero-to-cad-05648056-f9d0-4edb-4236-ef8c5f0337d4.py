import sand3d as s3d

BASE_SIZE = 50.0
BASE_THICKNESS = 10.0
MOUNT_HEIGHT = 80.0
TOP_RADIUS = 30.0
STEP_COUNT = 6
HOLE_DIAMETER = 5.0
HOLE_SPACING = 30.0
EDGE_CHAMFER = 1.0
RIB_WIDTH = 5.0
RIB_HEIGHT = 15.0

part = s3d.box("Part", RIB_HEIGHT, RIB_WIDTH, MOUNT_HEIGHT)
part = s3d.at(part, x=RIB_HEIGHT / 2, y=BASE_SIZE / 2 + RIB_WIDTH / 2, z=0)
part = s3d.chamfer(part, EDGE_CHAMFER, edges="top bottom")