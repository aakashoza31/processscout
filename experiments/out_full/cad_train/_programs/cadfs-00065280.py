import sand3d as s3d
HEIGHT = 600
MAIN_LENGTH = 2300
SLOPE_RISE = 600
SLOPE_RUN = 160.77
UPPER_EXTENSION = 200
OVERALL_LENGTH = MAIN_LENGTH + SLOPE_RUN + UPPER_EXTENSION
EXTRUSION_DEPTH = 1650
SLOT_WIDTH = 150
SLOT_HEIGHT = 250
SLOT_DEPTH = 250
SLOT_GAP = 30
SLOT_COUNT = 3
body = s3d.extrude("ParametricSolid", s3d.poly([(-OVERALL_LENGTH / 2, 0), (-OVERALL_LENGTH / 2, HEIGHT), (MAIN_LENGTH - OVERALL_LENGTH / 2, HEIGHT), (MAIN_LENGTH + SLOPE_RUN - OVERALL_LENGTH / 2, HEIGHT + SLOPE_RISE), (OVERALL_LENGTH / 2, HEIGHT + SLOPE_RISE), (OVERALL_LENGTH / 2, 0)]), EXTRUSION_DEPTH, both=True)
body = s3d.at(body, rx=90)
slot_x = OVERALL_LENGTH - 20 - SLOT_WIDTH / 2 - OVERALL_LENGTH / 2
slot_y = EXTRUSION_DEPTH / 2 - SLOT_DEPTH / 2
slot_top_z = HEIGHT + SLOPE_RISE - SLOT_GAP - SLOT_HEIGHT / 2
cutters = [s3d.at(s3d.box("SlotCutter", SLOT_WIDTH, SLOT_DEPTH, SLOT_HEIGHT), x=slot_x, y=slot_y, z=slot_top_z), s3d.at(s3d.box("SlotCutter", SLOT_WIDTH, SLOT_DEPTH, SLOT_HEIGHT), x=slot_x, y=slot_y, z=slot_top_z - SLOT_HEIGHT - SLOT_GAP), s3d.at(s3d.box("SlotCutter", SLOT_WIDTH, SLOT_DEPTH, SLOT_HEIGHT), x=slot_x, y=slot_y, z=slot_top_z - 2 * (SLOT_HEIGHT + SLOT_GAP))]
s3d.cut(body, cutters)