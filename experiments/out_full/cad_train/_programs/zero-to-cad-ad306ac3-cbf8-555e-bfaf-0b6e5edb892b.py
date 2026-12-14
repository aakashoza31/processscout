import sand3d as s3d

TOTAL_LENGTH = 100.0
BASE_WIDTH = 60.0
BASE_HEIGHT = 40.0
TOP_WIDTH = 30.0
TOP_HEIGHT = 20.0
LOFT_STEPS = 4
CHAMFER_DISTANCE = 1.0
SLOT_WIDTH = 4.0
SLOT_LENGTH = 12.0
SLOT_SPACING = 8.0
SLOTS_PER_ROW = 4
ROWS = 3

body = s3d.loft("TaperedBody", s3d.at(s3d.rect(BASE_WIDTH, BASE_HEIGHT), z=0), s3d.at(s3d.rect(52.5, 35), z=25), s3d.at(s3d.rect(45, 30), z=50), s3d.at(s3d.rect(37.5, 25), z=75), s3d.at(s3d.rect(TOP_WIDTH, TOP_HEIGHT), z=TOTAL_LENGTH))
s3d.chamfer(body, CHAMFER_DISTANCE, edges="all", angle=1)
side_slope = (BASE_HEIGHT - TOP_HEIGHT) / (2 * TOTAL_LENGTH)
tangent_length = (1 + side_slope * side_slope) ** 0.5
tangent = (0.0, -side_slope / tangent_length, 1.0 / tangent_length)
normal = (0.0, 1.0 / tangent_length, side_slope / tangent_length)
frames = []
for x in (-18.0, -6.0, 6.0, 18.0):
    for zlocal in (-20.0, 0.0, 20.0):
        cz = TOTAL_LENGTH / 2 + zlocal
        cy = BASE_HEIGHT / 2 - side_slope * cz
        frames.append(s3d.Frame((x, cy, cz), normal=normal, up=tangent))
tool = s3d.extrude("SlotCutter", s3d.rect(SLOT_WIDTH, SLOT_LENGTH), TOTAL_LENGTH + 4, both=True)
tool = s3d.at(tool, on=frames)
s3d.cut(body, tool)