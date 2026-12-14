import sand3d as s3d
PLATE_LENGTH = 100.0
PLATE_WIDTH = 80.0
PLATE_THICKNESS = 5.0
RIB_WIDTH = 4.0
RIB_SPACING = 8.0
RIB_HEIGHT = 7.0
VENT_SLOT_SIZE = 6.0
VENT_ROWS = 5
VENT_COLUMNS = 6
VENT_MARGIN = 12.0
CHAMFER_SIZE = 1.0

def rib(y):
    part = s3d.at(s3d.box("rib", PLATE_LENGTH, RIB_WIDTH, RIB_HEIGHT), y=y, z=PLATE_THICKNESS / 2)
    s3d.chamfer(part, CHAMFER_SIZE, edges="top")
    return part

plate = s3d.box("plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
s3d.join(plate, rib(-30), rib(-18), rib(-6), rib(6), rib(18))
vent_tool = s3d.at(s3d.extrude("vent cutter", s3d.rect(VENT_SLOT_SIZE, VENT_SLOT_SIZE), PLATE_THICKNESS + 0.01), z=PLATE_THICKNESS / 2 + RIB_HEIGHT - (PLATE_THICKNESS + 0.01))
vents = s3d.at(vent_tool, on=s3d.grid(VENT_COLUMNS, VENT_ROWS, 14, 12.5))
s3d.cut(plate, vents)