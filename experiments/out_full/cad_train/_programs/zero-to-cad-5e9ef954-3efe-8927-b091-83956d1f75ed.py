import sand3d as s3d

TOTAL_LEN = 80.0
INLET_RADIUS = 20.0
CHANNEL_RADIUS = 12.0
STEP_LEN = 20.0
WALL_THICKNESS = 4.0
FILLET_RADIUS = 2.0
VENT_DIA = 4.0
VENT_ROWS = 3
VENT_COLS = 5

outer_half_width = INLET_RADIUS + WALL_THICKNESS
outer_height = 2 * outer_half_width
main_len = TOTAL_LEN - STEP_LEN

body = s3d.box("result", TOTAL_LEN, outer_height, outer_height)
s3d.fillet(body, FILLET_RADIUS, edges="top")

step_cavity = s3d.at(s3d.cylinder("step cavity", 2 * INLET_RADIUS, STEP_LEN), x=STEP_LEN / 2)
s3d.cut(body, step_cavity)
main_cavity = s3d.at(s3d.cylinder("main cavity", 2 * CHANNEL_RADIUS, main_len), x=STEP_LEN + main_len / 2)
s3d.cut(body, main_cavity)

vent_frame = s3d.Frame((0, outer_half_width, 0), normal=(0, 1, 0), up=(0, 0, 1))
vents = s3d.grid(VENT_COLS, VENT_ROWS, main_len / (VENT_COLS + 1), outer_height / (VENT_ROWS + 1), on=vent_frame)
vents = vents.move(x=STEP_LEN + main_len / (VENT_COLS + 1) - TOTAL_LEN / 2, z=-outer_half_width + outer_height / (VENT_ROWS + 1))
s3d.hole(body, VENT_DIA, on=vents)