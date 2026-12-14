import sand3d as s3d
RAIL_LENGTH = 80.0
RAIL_WIDTH = 40.0
RAIL_BASE_THICKNESS = 5.0
RAIL_EXTRA_HEIGHT = 5.0
RAIL_MARGIN = 5.0
SLOT_WIDTH = 5.0
SLOT_LENGTH = 30.0
NUM_SLOTS = 3
HOLE_DIAMETER = 6.0
HOLE_SPACING = 50.0
RIB_HEIGHT = 3.0
RIB_THICKNESS = 2.0
CHAMFER_DISTANCE = 2.0
RAIL_HEIGHT = RAIL_BASE_THICKNESS + RAIL_EXTRA_HEIGHT
SLOT_START_Y = -RAIL_WIDTH / 2 + RAIL_MARGIN + SLOT_LENGTH / 2
SLOT_SPACING_Y = (RAIL_WIDTH - 2 * RAIL_MARGIN - SLOT_LENGTH) / (NUM_SLOTS - 1)
CUTTER_DEPTH = RAIL_HEIGHT + RAIL_BASE_THICKNESS
base = s3d.box("base", RAIL_LENGTH, RAIL_WIDTH, RAIL_BASE_THICKNESS)
rail = s3d.box("rail", RAIL_LENGTH - 2 * RAIL_MARGIN, RAIL_BASE_THICKNESS, RAIL_HEIGHT)
s3d.join(base, rail)
slot_tool = s3d.at(s3d.extrude("slot cutter", s3d.rect(SLOT_WIDTH, SLOT_LENGTH), CUTTER_DEPTH), z=0)
s3d.cut(base, s3d.at(s3d.copy(slot_tool), y=SLOT_START_Y), s3d.at(s3d.copy(slot_tool), y=SLOT_START_Y + SLOT_SPACING_Y), s3d.at(s3d.copy(slot_tool), y=SLOT_START_Y + 2 * SLOT_SPACING_Y))
s3d.delete(slot_tool)
s3d.hole(base, HOLE_DIAMETER, on=[(-HOLE_SPACING / 2, 0), (HOLE_SPACING / 2, 0)])
left_rib_y = -RAIL_WIDTH / 2 + RIB_THICKNESS / 2
right_rib_y = RAIL_WIDTH / 2 - RIB_THICKNESS / 2
left_rib = s3d.extrude("left rib", s3d.poly([(0, 0), (RIB_THICKNESS, 0), (RIB_THICKNESS, RIB_HEIGHT)]), RAIL_LENGTH, on=s3d.Frame((-RAIL_LENGTH / 2, left_rib_y, 0), normal=(1, 0, 0), up=(0, 0, 1)))
right_rib = s3d.extrude("right rib", s3d.poly([(0, 0), (RIB_THICKNESS, 0), (RIB_THICKNESS, RIB_HEIGHT)]), RAIL_LENGTH, on=s3d.Frame((-RAIL_LENGTH / 2, right_rib_y, 0), normal=(1, 0, 0), up=(0, 0, 1)))
s3d.join(base, left_rib, right_rib)
s3d.chamfer(base, CHAMFER_DISTANCE, angle=30)
