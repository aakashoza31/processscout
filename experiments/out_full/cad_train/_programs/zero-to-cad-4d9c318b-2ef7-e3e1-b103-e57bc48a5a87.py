import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 20.0
RIB_WIDTH = 12.0
CHAMFER_DIST = 2.0

plate = s3d.at(s3d.box("Plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS), x=-3, y=-3)
rib_profile = s3d.poly([(0, 0), (RIB_WIDTH, 0), (RIB_WIDTH, RIB_WIDTH / 2), (RIB_WIDTH / 2, RIB_WIDTH), (0, RIB_WIDTH)])

def corner_rib(x, y):
    return s3d.at(s3d.extrude("Rib", rib_profile, PLATE_THICKNESS), x=x - 3, y=y - 3)

rib_a = corner_rib(34, 24)
rib_b = corner_rib(-34, 24)
rib_c = corner_rib(34, -24)
s3d.join(plate, rib_a, rib_b, rib_c)
s3d.chamfer(plate, CHAMFER_DIST, angle=30)