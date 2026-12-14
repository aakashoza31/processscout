import sand3d as s3d

OVERALL_SIZE = 80.0
ARM_LENGTH = 30.0
ARM_WIDTH = 12.0
ARM_THICKNESS = 10.0
CENTRAL_BLOCK_SIDE = ARM_WIDTH
CENTRAL_HOLE_RADIUS = 4.0
TAPER_EXTRA = 4.0
CHAMFER_SIZE = 0.8
MOUNT_HOLE_DIA = 3.0
MOUNT_HOLE_OFFSET = 6.0
RIB_THICKNESS = 2.0
RIB_WIDTH = 4.0
OVERLAP = 0.5

half_base = ARM_WIDTH / 2
half_outer = (ARM_WIDTH + TAPER_EXTRA) / 2
arm_start = CENTRAL_BLOCK_SIDE / 2 - OVERLAP


def arm(angle):
    shape = s3d.extrude("arm", s3d.poly([(0, -half_base), (0, half_base), (ARM_LENGTH, half_outer), (ARM_LENGTH, -half_outer)]), ARM_THICKNESS)
    return s3d.at(shape, x=arm_start, rz=angle)


bracket = s3d.box("CrossBracket", CENTRAL_BLOCK_SIDE, CENTRAL_BLOCK_SIDE, ARM_THICKNESS)
bracket = s3d.join(bracket, [arm(angle) for angle in (0, 90, 180, 270)])
rib_y = CENTRAL_BLOCK_SIDE / 2 - RIB_THICKNESS / 2
rib_a = s3d.at(s3d.box("rib horizontal", RIB_WIDTH, RIB_THICKNESS, ARM_THICKNESS), y=rib_y)
rib_b = s3d.at(s3d.box("rib vertical", RIB_THICKNESS, RIB_WIDTH, ARM_THICKNESS), x=rib_y)
bracket = s3d.join(bracket, rib_a, rib_b)
s3d.hole(bracket, CENTRAL_HOLE_RADIUS * 2)
mount_distance = CENTRAL_BLOCK_SIDE / 2 + MOUNT_HOLE_OFFSET
s3d.hole(bracket, MOUNT_HOLE_DIA, on=[(mount_distance, 0), (-mount_distance, 0), (0, mount_distance), (0, -mount_distance)])
s3d.chamfer(bracket, CHAMFER_SIZE)