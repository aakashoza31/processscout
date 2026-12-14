import sand3d as s3d

KNOB_THICKNESS = 12.0
TOTAL_HEIGHT = 40.0
BASE_WIDTH = 60.0
STEP_WIDTH = 40.0
STEP_HEIGHT = 15.0
MIDDLE_HEIGHT = 20.0
LOWER_SECTION_HEIGHT = 5.0
CENTRAL_HOLE_DIAMETER = 10.0
LOWER_CHAMFER = 1.0
KNURL_DIAMETER = 2.0
KNURL_DEPTH = 1.0
KNURL_PITCH = 4.0
KNURL_ROWS = 3
KNURL_COLUMNS = 6

middle_top = STEP_HEIGHT + MIDDLE_HEIGHT
half_base_width = BASE_WIDTH / 2
half_step_width = STEP_WIDTH / 2
profile = s3d.poly([(-half_base_width, 0), (half_base_width, 0), (half_base_width, STEP_HEIGHT), (half_step_width, STEP_HEIGHT), (half_step_width, middle_top), (half_base_width, middle_top), (half_base_width, TOTAL_HEIGHT), (-half_base_width, TOTAL_HEIGHT), (-half_base_width, middle_top), (-half_step_width, middle_top), (-half_step_width, STEP_HEIGHT), (-half_base_width, STEP_HEIGHT)])
part = s3d.at(s3d.extrude("Knob", profile, KNOB_THICKNESS, both=True), rx=90)
s3d.hole(part, CENTRAL_HOLE_DIAMETER, depth=KNOB_THICKNESS + 2, on=s3d.Frame(normal=(0, 1, 0), up=(0, 0, 1)))
