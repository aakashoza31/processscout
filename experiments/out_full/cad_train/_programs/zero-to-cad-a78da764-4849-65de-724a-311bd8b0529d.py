import sand3d as s3d

THICKNESS = 12.0
HUB_RADIUS = 12.0
ARM_WIDTH = 22.0
ARM_LENGTH = 38.0
CLEARANCE_DIA = 8.0
CHAMFER_SIZE = 2.0
RIB_HEIGHT = 5.0
RIB_WIDTH = 8.0
RIB_LENGTH = ARM_LENGTH

full_arm = ARM_LENGTH + HUB_RADIUS
plate = s3d.join(
    s3d.box("vertical arm", ARM_WIDTH, 2 * full_arm, THICKNESS),
    s3d.box("horizontal arm", 2 * full_arm, ARM_WIDTH, THICKNESS),
    s3d.cylinder("hub", 2 * HUB_RADIUS, THICKNESS),
)
s3d.chamfer(plate, CHAMFER_SIZE, edges="side")
s3d.hole(plate, CLEARANCE_DIA)
rib_offset = full_arm + RIB_HEIGHT / 2
ribs = [
    s3d.at(s3d.box("rib", RIB_HEIGHT, RIB_WIDTH, RIB_LENGTH), x=rib_offset, z=(THICKNESS - RIB_LENGTH) / 2),
    s3d.at(s3d.box("rib", RIB_HEIGHT, RIB_WIDTH, RIB_LENGTH), x=-rib_offset, z=(THICKNESS - RIB_LENGTH) / 2),
    s3d.at(s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, RIB_LENGTH), y=rib_offset, z=(THICKNESS - RIB_LENGTH) / 2),
    s3d.at(s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, RIB_LENGTH), y=-rib_offset, z=(THICKNESS - RIB_LENGTH) / 2),
]
s3d.join(plate, ribs)