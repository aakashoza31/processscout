import sand3d as s3d

PANEL_LENGTH = 80.0
START_WIDTH = 20.0
END_WIDTH = 80.0
START_THICKNESS = 5.0
END_THICKNESS = 20.0
NUM_STEPS = 8
STEP_LEN = PANEL_LENGTH / NUM_STEPS
RIB_HEIGHT = 8.0
RIB_WIDTH = 3.0
RIB_SPACING_X = 12.0
VENT_SLOT_W = 5.0
VENT_SLOT_H = 15.0
VENT_SPACING_X = 12.0
VENT_SPACING_Y = 12.0
CHAMFER_DIST = 1.0

panel = s3d.loft("Panel",
    s3d.at(s3d.rect(START_WIDTH, START_THICKNESS), z=0),
    s3d.at(s3d.rect(END_WIDTH, END_THICKNESS), z=PANEL_LENGTH))
s3d.chamfer(panel, CHAMFER_DIST)
vent_count_x = int(END_WIDTH / VENT_SPACING_X)
vent_count_y = int(END_THICKNESS / VENT_SPACING_Y)
cutter = s3d.box("Vent cutter", VENT_SLOT_W, VENT_SLOT_H, PANEL_LENGTH + 2 * CHAMFER_DIST)
cutters = s3d.at(cutter, on=s3d.grid(vent_count_x, vent_count_y, VENT_SPACING_X, VENT_SPACING_Y).move(z=PANEL_LENGTH / 2))
s3d.cut(panel, cutters)