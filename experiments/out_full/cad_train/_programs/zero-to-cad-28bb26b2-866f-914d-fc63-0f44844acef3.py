import sand3d as s3d

BASE_WIDTH = 80.0
BASE_DEPTH = 30.0
BASE_THICKNESS = 10.0
SOCKET_DIAMETER = 20.0
SOCKET_DEPTH = 12.0
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_MARGIN = 8.0
CHAMFER_DIM = 1.0
CATCH_THICKNESS = 5.0
CATCH_HEIGHT = 15.0
CATCH_LENGTH = 20.0
CATCH_OFFSET_FROM_TOP = 5.0
RIB_THICKNESS = 2.0
SPRING_CATCH_DIAMETER = 6.0
SPRING_CATCH_DEPTH = 4.0

plate = s3d.box("base_plate", BASE_WIDTH, BASE_DEPTH, BASE_THICKNESS)
s3d.chamfer(plate, CHAMFER_DIM, angle=30)
s3d.pocket(plate, s3d.circle(SOCKET_DIAMETER), depth=SOCKET_DEPTH, on=plate.face("top"))
s3d.hole(plate, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 2, BASE_WIDTH - 2 * MOUNT_MARGIN, BASE_DEPTH - 2 * MOUNT_MARGIN))
rib = s3d.box("rib", BASE_WIDTH - 20, BASE_DEPTH - 10, RIB_THICKNESS)
rib = s3d.at(rib, z=-RIB_THICKNESS)
s3d.join(plate, rib)
catch_x = BASE_WIDTH / 2 - CATCH_THICKNESS / 2
catch_z = CATCH_OFFSET_FROM_TOP + CATCH_HEIGHT / 2
catch = s3d.box("catch_body", CATCH_LENGTH, CATCH_THICKNESS, CATCH_HEIGHT)
catch = s3d.at(catch, x=catch_x + CATCH_LENGTH / 2, z=catch_z - CATCH_HEIGHT / 2)
notch = s3d.box("catch_notch", CATCH_LENGTH + 2 * CHAMFER_DIM, CATCH_THICKNESS / 2, CATCH_HEIGHT / 2)
notch = s3d.at(notch, x=catch_x + CATCH_LENGTH / 2, z=CATCH_OFFSET_FROM_TOP + CATCH_HEIGHT / 4 - CATCH_HEIGHT / 4)
s3d.cut(catch, notch)
spring_tool = s3d.cylinder("spring_bore", SPRING_CATCH_DIAMETER, SPRING_CATCH_DEPTH)
spring_tool = s3d.at(spring_tool, x=catch_x + CATCH_LENGTH / 2 - SPRING_CATCH_DEPTH / 2, z=catch_z - CATCH_HEIGHT / 2, ry=90)
s3d.cut(catch, spring_tool)
s3d.chamfer(catch, CHAMFER_DIM, angle=30)
s3d.join(plate, catch)