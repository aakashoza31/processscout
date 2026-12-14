import sand3d as s3d

TOTAL_HEIGHT = 80.0
BASE_WIDTH = 70.0
BASE_LENGTH = 50.0
BASE_THICKNESS = 8.0
TOP_WIDTH = 40.0
TOP_LENGTH = 30.0
TOP_THICKNESS = 6.0
INTERMEDIATE_STEPS = 4
HOLE_DIAMETER = 6.0
HOLE_OFFSET_X = 0.0
HOLE_OFFSET_Y = 0.0
CHAMFER_SIZE = 1.0
RIB_THICKNESS = 2.0
RIB_WIDTH = 5.0
RIB_SPACING = 12.0

section_w1 = BASE_WIDTH - (BASE_WIDTH - TOP_WIDTH) / (INTERMEDIATE_STEPS + 1)
section_l1 = BASE_LENGTH - (BASE_LENGTH - TOP_LENGTH) / (INTERMEDIATE_STEPS + 1)
section_z1 = BASE_THICKNESS + (TOTAL_HEIGHT - BASE_THICKNESS - TOP_THICKNESS) / (INTERMEDIATE_STEPS + 1)
section_w2 = BASE_WIDTH - 2 * (BASE_WIDTH - TOP_WIDTH) / (INTERMEDIATE_STEPS + 1)
section_l2 = BASE_LENGTH - 2 * (BASE_LENGTH - TOP_LENGTH) / (INTERMEDIATE_STEPS + 1)
section_z2 = section_z1 + BASE_THICKNESS + 2 * (TOTAL_HEIGHT - BASE_THICKNESS - TOP_THICKNESS) / (INTERMEDIATE_STEPS + 1)
section_w3 = BASE_WIDTH - 3 * (BASE_WIDTH - TOP_WIDTH) / (INTERMEDIATE_STEPS + 1)
section_l3 = BASE_LENGTH - 3 * (BASE_LENGTH - TOP_LENGTH) / (INTERMEDIATE_STEPS + 1)
section_z3 = section_z2 + BASE_THICKNESS + 3 * (TOTAL_HEIGHT - BASE_THICKNESS - TOP_THICKNESS) / (INTERMEDIATE_STEPS + 1)
section_w4 = BASE_WIDTH - 4 * (BASE_WIDTH - TOP_WIDTH) / (INTERMEDIATE_STEPS + 1)
section_l4 = BASE_LENGTH - 4 * (BASE_LENGTH - TOP_LENGTH) / (INTERMEDIATE_STEPS + 1)
section_z4 = section_z3 + BASE_THICKNESS + 4 * (TOTAL_HEIGHT - BASE_THICKNESS - TOP_THICKNESS) / (INTERMEDIATE_STEPS + 1)
section_z5 = section_z4 + TOTAL_HEIGHT - BASE_THICKNESS - TOP_THICKNESS
body = s3d.loft("PneumaticActuatorBracket",
    s3d.at(s3d.rect(BASE_WIDTH, BASE_LENGTH), z=0),
    s3d.at(s3d.rect(section_w1, section_l1), z=section_z1),
    s3d.at(s3d.rect(section_w2, section_l2), z=section_z2),
    s3d.at(s3d.rect(section_w3, section_l3), z=section_z3),
    s3d.at(s3d.rect(section_w4, section_l4), z=section_z4),
    s3d.at(s3d.rect(TOP_WIDTH, TOP_LENGTH), z=section_z5))
s3d.chamfer(body, CHAMFER_SIZE, angle=45)
rib_height = TOTAL_HEIGHT - BASE_THICKNESS - TOP_THICKNESS
rib_count = int((BASE_WIDTH - RIB_WIDTH) // RIB_SPACING) + 1
ribs = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_THICKNESS, rib_height),
    on=s3d.grid(rib_count, 1, RIB_SPACING), z=BASE_THICKNESS)
s3d.join(body, ribs)
s3d.hole(body, HOLE_DIAMETER, on=(HOLE_OFFSET_X, HOLE_OFFSET_Y))