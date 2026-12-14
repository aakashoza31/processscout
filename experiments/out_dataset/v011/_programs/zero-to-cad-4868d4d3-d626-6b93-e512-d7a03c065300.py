import sand3d as s3d
BASE_WIDTH = 80.0
BASE_HEIGHT = 50.0
BASE_THICKNESS = 10.0
RIB_HEIGHT = 15.0
RIB_LENGTH = 60.0
RIB_WIDTH = 5.0
CHAMFER_DIST = 1.0
HOLE_DIAMETER = 8.0
base = s3d.box("WallMountSupport", BASE_WIDTH, BASE_HEIGHT, BASE_THICKNESS)
rib_profile = s3d.poly([(-RIB_LENGTH / 2, -BASE_HEIGHT / 2), (RIB_LENGTH / 2, -BASE_HEIGHT / 2), (0, -BASE_HEIGHT / 2 + RIB_WIDTH)])
rib = s3d.at(s3d.extrude("Rib", rib_profile, RIB_HEIGHT), z=BASE_THICKNESS)
part = s3d.join(base, rib)
s3d.chamfer(part, CHAMFER_DIST, edges="side")
s3d.hole(part, HOLE_DIAMETER, on=(0, -BASE_HEIGHT / 2 + RIB_WIDTH / 3))