import sand3d as s3d

OVERALL_SPAN = 80
ARM_WIDTH = 20
THICKNESS = 8
CORNER_RADIUS = 5
RIB_WIDTH = 12
RIB_LENGTH = 70
RIB_HEIGHT = 3
SLOT_WIDTH = 6
SLOT_LENGTH = 12
HOLE_DIA = 4
CHAMFER_SIZE = 1
POCKET_DEPTH = 2
POCKET_MARGIN = 2

corner_offset = OVERALL_SPAN / 2 - ARM_WIDTH / 2
slot_offset_h = OVERALL_SPAN / 2 - SLOT_LENGTH / 2
slot_offset_v = OVERALL_SPAN / 2 - SLOT_LENGTH / 2
pocket_size = ARM_WIDTH - POCKET_MARGIN
cutter_extra = THICKNESS + RIB_HEIGHT + CHAMFER_SIZE
half_span = OVERALL_SPAN / 2
half_arm = ARM_WIDTH / 2
outline = [(-half_arm, -half_span), (half_arm, -half_span), (half_arm, -half_arm), (half_span, -half_arm), (half_span, half_arm), (half_arm, half_arm), (half_arm, half_span), (-half_arm, half_span), (-half_arm, half_arm), (-half_span, half_arm), (-half_span, -half_arm), (-half_arm, -half_arm)]
base = s3d.extrude("Base", s3d.poly(outline, fillet=CORNER_RADIUS), THICKNESS)
rib = s3d.at(s3d.extrude("Central rib", s3d.rect(RIB_WIDTH, RIB_LENGTH), RIB_HEIGHT), z=THICKNESS)
s3d.join(base, rib)
s3d.cut(base,
    s3d.at(s3d.box("Horizontal slot", SLOT_WIDTH, SLOT_LENGTH, cutter_extra), x=slot_offset_h, z=-THICKNESS/2 + CHAMFER_SIZE),
    s3d.at(s3d.box("Horizontal slot", SLOT_WIDTH, SLOT_LENGTH, cutter_extra), x=-slot_offset_h, z=-THICKNESS/2 + CHAMFER_SIZE),
    s3d.at(s3d.box("Vertical slot", SLOT_LENGTH, SLOT_WIDTH, cutter_extra), y=slot_offset_v, z=-THICKNESS/2 + CHAMFER_SIZE),
    s3d.at(s3d.box("Vertical slot", SLOT_LENGTH, SLOT_WIDTH, cutter_extra), y=-slot_offset_v, z=-THICKNESS/2 + CHAMFER_SIZE))
s3d.hole(base, HOLE_DIA, on=s3d.ring(4, OVERALL_SPAN/2, start=0, angle=360))
pocket_tool = s3d.at(s3d.box("Underside pocket", pocket_size, pocket_size, POCKET_DEPTH), z=0)
s3d.cut(base, pocket_tool)
s3d.chamfer(base, CHAMFER_SIZE, edges="top")