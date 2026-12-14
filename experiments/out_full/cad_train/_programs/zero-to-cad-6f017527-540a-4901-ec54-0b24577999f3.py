import sand3d as s3d

HOUSING_LENGTH = 80.0
BASE_WIDTH = 50.0
BASE_HEIGHT = 30.0
CAVITY_WIDTH = 40.0
CAVITY_HEIGHT = 20.0
OUTER_RADIUS = 35.0
WALL_THICKNESS = 5.0
THREAD_DIAMETER = 10.0
THREAD_LENGTH = 15.0
CHAMFER_DISTANCE = 1.0
RIB_HEIGHT = 10.0
RIB_SPACING = 8.0
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_OFFSET = 20.0

cavity_depth = HOUSING_LENGTH - THREAD_LENGTH
housing = s3d.loft("housing", s3d.at(s3d.rect(BASE_WIDTH, BASE_HEIGHT), z=0), s3d.at(s3d.circle(OUTER_RADIUS * 2), z=HOUSING_LENGTH))
cavity = s3d.at(s3d.box("cavity", CAVITY_WIDTH, CAVITY_HEIGHT, cavity_depth), z=0)
s3d.cut(housing, cavity)
insert = s3d.at(s3d.cylinder("insert", THREAD_DIAMETER, THREAD_LENGTH - CHAMFER_DISTANCE), z=cavity_depth)
tip = s3d.at(s3d.cone("insert_tip", THREAD_DIAMETER, CHAMFER_DISTANCE, d2=THREAD_DIAMETER - 2 * CHAMFER_DISTANCE), z=HOUSING_LENGTH - CHAMFER_DISTANCE)
s3d.join(housing, insert, tip)
rib_width = WALL_THICKNESS + 0.2
rib_a = s3d.at(s3d.box("rib", rib_width, RIB_HEIGHT, cavity_depth), x=-CAVITY_WIDTH / 2 - WALL_THICKNESS / 2, y=-CAVITY_HEIGHT / 2 + RIB_SPACING / 2, z=0)
rib_b = s3d.at(s3d.box("rib", rib_width, RIB_HEIGHT, cavity_depth), x=-CAVITY_WIDTH / 2 - WALL_THICKNESS / 2, y=-CAVITY_HEIGHT / 2 + RIB_SPACING / 2 + RIB_SPACING, z=0)
s3d.join(housing, rib_a, rib_b)