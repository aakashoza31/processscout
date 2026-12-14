import sand3d as s3d

STUB_SIDE = 20.0
STUB_LENGTH = 15.0
CAVITY_WIDTH = 70.0
CAVITY_HEIGHT = 40.0
CAVITY_LENGTH = 15.0
TOTAL_LENGTH = STUB_LENGTH + CAVITY_LENGTH
RIB_THICKNESS = 3.0
RIB_HEIGHT = 25.0
RIB_GAP = 2.0
CHAMFER_SIZE = 1.0
STEPS = 4
STEP_LENGTH = TOTAL_LENGTH / (STEPS + 1)

body = s3d.loft("LoftBody",
    s3d.at(s3d.rect(STUB_SIDE, STUB_SIDE), on=s3d.Frame((0, 0, 0))),
    s3d.at(s3d.ellipse(2 * (STUB_SIDE + (CAVITY_WIDTH - STUB_SIDE) / 5), 2 * (STUB_SIDE + (CAVITY_HEIGHT - STUB_SIDE) / 5)), on=s3d.Frame((0, 0, STEP_LENGTH))),
    s3d.at(s3d.ellipse(2 * (STUB_SIDE + 2 * (CAVITY_WIDTH - STUB_SIDE) / 5), 2 * (STUB_SIDE + 2 * (CAVITY_HEIGHT - STUB_SIDE) / 5)), on=s3d.Frame((0, 0, 3 * STEP_LENGTH))),
    s3d.at(s3d.ellipse(2 * (STUB_SIDE + 3 * (CAVITY_WIDTH - STUB_SIDE) / 5), 2 * (STUB_SIDE + 3 * (CAVITY_HEIGHT - STUB_SIDE) / 5)), on=s3d.Frame((0, 0, 6 * STEP_LENGTH))),
    s3d.at(s3d.ellipse(2 * (STUB_SIDE + 4 * (CAVITY_WIDTH - STUB_SIDE) / 5), 2 * (STUB_SIDE + 4 * (CAVITY_HEIGHT - STUB_SIDE) / 5)), on=s3d.Frame((0, 0, 10 * STEP_LENGTH))),
    s3d.at(s3d.ellipse(2 * CAVITY_WIDTH, 2 * CAVITY_HEIGHT), on=s3d.Frame((0, 0, 15 * STEP_LENGTH)))
)
rib = s3d.at(s3d.box("Rib", RIB_THICKNESS, RIB_HEIGHT, TOTAL_LENGTH), x=CAVITY_WIDTH / 2 + RIB_GAP + RIB_THICKNESS / 2)
s3d.join(body, rib)
s3d.chamfer(body, CHAMFER_SIZE, angle=30)