import sand3d as s3d

PLATE_LENGTH = 100.0
PLATE_WIDTH = 70.0
PLATE_THICKNESS = 5.0
RIM_CHAMFER = 2.0
RIB_WIDTH = 12.0
RIB_HEIGHT = 5.0
SLOT_WIDTH = 8.0
SLOT_LENGTH = 20.0
SLOT_SPACING_X = 18.0
SLOT_SPACING_Y = 20.0
NUM_ROWS = 3
SLOTS_PER_ROW = 4
ROW_OFFSET = 5.0
EDGE_CLEARANCE = 5.0

plate = s3d.box("plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
rib = s3d.at(s3d.box("rib", RIB_WIDTH, PLATE_WIDTH, RIB_HEIGHT), z=PLATE_THICKNESS)
s3d.join(plate, rib)
s3d.chamfer(plate, RIM_CHAMFER, edges="side")
slots = s3d.extrude("slot cutters", s3d.rect(SLOT_WIDTH, SLOT_LENGTH), PLATE_THICKNESS * 1.1, both=True)
slot_frames = [s3d.Frame((-41.0, -20.0, PLATE_THICKNESS / 2)), s3d.Frame((-23.0, -20.0, PLATE_THICKNESS / 2)), s3d.Frame((13.0, -20.0, PLATE_THICKNESS / 2)), s3d.Frame((31.0, -20.0, PLATE_THICKNESS / 2)), s3d.Frame((-18.0, 0.0, PLATE_THICKNESS / 2)), s3d.Frame((18.0, 0.0, PLATE_THICKNESS / 2)), s3d.Frame((-41.0, 20.0, PLATE_THICKNESS / 2)), s3d.Frame((-23.0, 20.0, PLATE_THICKNESS / 2)), s3d.Frame((13.0, 20.0, PLATE_THICKNESS / 2)), s3d.Frame((31.0, 20.0, PLATE_THICKNESS / 2))]
s3d.cut(plate, s3d.at(slots, on=slot_frames))