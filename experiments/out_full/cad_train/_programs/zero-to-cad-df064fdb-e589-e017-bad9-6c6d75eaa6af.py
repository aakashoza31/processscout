import sand3d as s3d

OUTER_DIAMETER = 80.0
PLATE_THICKNESS = 8.0
INNER_DIAMETER = 20.0
TAP_HOLE_DIAMETER = 12.0
TAB_LENGTH = 30.0
TAB_WIDTH = 12.0
CHAMFER_SIZE = 0.8
SLOT_WIDTH = 8.0
SLOT_MARGIN = 5.0

outer_radius = OUTER_DIAMETER / 2
inner_radius = INNER_DIAMETER / 2
slot_length = outer_radius - inner_radius - SLOT_MARGIN
slot_center_offset = inner_radius + slot_length / 2
block_length = slot_length - SLOT_WIDTH

plate = s3d.cylinder("Plate", OUTER_DIAMETER, PLATE_THICKNESS)
tab_center_x = outer_radius - TAB_LENGTH / 2
tab = s3d.extrude("SideTab", s3d.poly([
    (tab_center_x - TAB_LENGTH / 2 + CHAMFER_SIZE, -TAB_WIDTH / 2),
    (tab_center_x + TAB_LENGTH / 2 - CHAMFER_SIZE, -TAB_WIDTH / 2),
    (tab_center_x + TAB_LENGTH / 2, -TAB_WIDTH / 2 + CHAMFER_SIZE),
    (tab_center_x + TAB_LENGTH / 2, TAB_WIDTH / 2 - CHAMFER_SIZE),
    (tab_center_x + TAB_LENGTH / 2 - CHAMFER_SIZE, TAB_WIDTH / 2),
    (tab_center_x - TAB_LENGTH / 2 + CHAMFER_SIZE, TAB_WIDTH / 2),
    (tab_center_x - TAB_LENGTH / 2, TAB_WIDTH / 2 - CHAMFER_SIZE),
    (tab_center_x - TAB_LENGTH / 2, -TAB_WIDTH / 2 + CHAMFER_SIZE),
]), PLATE_THICKNESS)
s3d.join(plate, tab)
s3d.hole(plate, TAP_HOLE_DIAMETER)
slot = s3d.extrude("SlotCutter", s3d.slot(slot_length, SLOT_WIDTH), PLATE_THICKNESS + 0.2)
slots = s3d.at(slot, x=slot_center_offset, z=-0.1, on=s3d.ring(4, 0))
s3d.cut(plate, slots)