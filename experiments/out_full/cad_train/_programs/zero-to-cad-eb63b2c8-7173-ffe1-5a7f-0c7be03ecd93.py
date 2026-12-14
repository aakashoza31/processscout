import sand3d as s3d

CENTRAL_DIAMETER = 30.0
CENTRAL_HEIGHT = 20.0
ARM_LENGTH = 35.0
ARM_WIDTH = 12.0
ARM_OVERLAP = 5.0
RIB_WIDTH = 4.0
RIB_THICKNESS = 5.0
RIB_SPACING = 15.0
HOLE_DIAMETER = 4.0
HOLE_SPACING = 12.0

arm_center_offset = CENTRAL_DIAMETER / 2 - ARM_OVERLAP / 2 + ARM_LENGTH / 2
rib_count = int(ARM_LENGTH // RIB_SPACING)
hole_count = int(ARM_LENGTH // HOLE_SPACING)
rib_height = ARM_WIDTH - 2 * RIB_THICKNESS
arm_end = arm_center_offset + ARM_LENGTH / 2

result = s3d.cylinder("central", CENTRAL_DIAMETER, CENTRAL_HEIGHT)
arm_y = s3d.box("arm y", ARM_WIDTH, ARM_LENGTH, CENTRAL_HEIGHT)
arm_x = s3d.box("arm x", ARM_LENGTH, ARM_WIDTH, CENTRAL_HEIGHT)
result = s3d.join(result,
    s3d.at(arm_y, y=arm_center_offset),
    s3d.at(s3d.copy(arm_y), y=-arm_center_offset),
    s3d.at(arm_x, x=arm_center_offset),
    s3d.at(s3d.copy(arm_x), x=-arm_center_offset))

def ribs_y(direction):
    rib = s3d.box("rib", RIB_WIDTH, RIB_THICKNESS, rib_height)
    return s3d.at(rib, y=direction * (arm_end + RIB_THICKNESS / 2), z=(CENTRAL_HEIGHT-rib_height)/2)

def ribs_x(direction):
    rib = s3d.box("rib", RIB_THICKNESS, RIB_WIDTH, rib_height)
    return s3d.at(rib, x=direction * (arm_end + RIB_THICKNESS / 2), z=(CENTRAL_HEIGHT-rib_height)/2)

for direction in (1, -1):
    result = s3d.join(result,
        s3d.at(ribs_y(direction), on=s3d.grid(rib_count, 1, RIB_SPACING)),
        s3d.at(ribs_x(direction), on=s3d.grid(rib_count, 1, RIB_SPACING).turn(rz=90)))

for direction in (1, -1):
    for i in range(hole_count):
        x = direction * (CENTRAL_DIAMETER / 2 + HOLE_SPACING / 2 + i * HOLE_SPACING)
        s3d.hole(result, HOLE_DIAMETER, on=s3d.Frame((x, 0, 0), normal=(1, 0, 0)), depth=CENTRAL_HEIGHT + 2)
