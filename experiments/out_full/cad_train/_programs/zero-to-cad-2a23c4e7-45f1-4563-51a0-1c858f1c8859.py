import sand3d as s3d

BASE_RADIUS = 10.0
TIP_RADIUS = 20.0
BASE_HEIGHT = 5.0
ARM_LENGTH = 60.0
CUTOUT_RADIUS = 6.0
CHAMFER_SIZE = 0.8
MOUNT_HOLE_DIAMETER = 4.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 8.0
RIB_DEPTH = 3.0
SLOT_WIDTH = 4.0
SLOT_LENGTH = 30.0
SLOT_DEPTH = 5.0
TOTAL_HEIGHT = BASE_HEIGHT + ARM_LENGTH
MOUNT_RADIUS = (BASE_RADIUS + TIP_RADIUS) / 2

base = s3d.cylinder("base", BASE_RADIUS * 2, BASE_HEIGHT)
arm = s3d.at(s3d.cone("arm", BASE_RADIUS * 2, ARM_LENGTH, d2=TIP_RADIUS * 2), z=BASE_HEIGHT)
body = s3d.join(base, arm)
body = s3d.cut(body, s3d.at(s3d.cylinder("central_cutout", CUTOUT_RADIUS * 2, TOTAL_HEIGHT + 5), z=-CHAMFER_SIZE))
s3d.chamfer(body, CHAMFER_SIZE, angle=1)
s3d.hole(body, MOUNT_HOLE_DIAMETER, on=s3d.ring(2, MOUNT_RADIUS))
rib = s3d.box("rib", RIB_WIDTH, RIB_DEPTH, RIB_HEIGHT)
rib = s3d.at(rib, x=BASE_RADIUS, y=-RIB_DEPTH / 2, z=BASE_HEIGHT - RIB_HEIGHT / 2)
s3d.join(body, rib)
slot = s3d.box("slot", SLOT_WIDTH, SLOT_DEPTH, SLOT_LENGTH)
slot = s3d.at(slot, x=BASE_RADIUS, y=-SLOT_DEPTH / 2, z=BASE_HEIGHT + ARM_LENGTH / 2 - SLOT_LENGTH / 2)
s3d.cut(body, slot)
