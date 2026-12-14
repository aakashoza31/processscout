import sand3d as s3d

BRACKET_LENGTH = 80.0
BRACKET_WIDTH = 40.0
BRACKET_THICKNESS = 8.0
SLOT_LENGTH = 40.0
SLOT_WIDTH = 12.0
FILLET_RADIUS = 4.0
CHAMFER_DISTANCE = 1.0
HOLE_DIAMETER = 6.0
HOLE_OFFSET_Y = 15.0
HOLE_SPACING_X = 30.0
RIB_THICKNESS = 4.0
RIB_HEIGHT = 6.0

slot_start = (BRACKET_LENGTH - SLOT_LENGTH) / 2
outline = s3d.poly([
    (slot_start, 0),
    (slot_start, SLOT_WIDTH),
    (slot_start + SLOT_LENGTH, SLOT_WIDTH),
    (slot_start + SLOT_LENGTH, 0),
    (BRACKET_LENGTH - CHAMFER_DISTANCE, 0),
    (BRACKET_LENGTH, CHAMFER_DISTANCE),
    (BRACKET_LENGTH, BRACKET_WIDTH - CHAMFER_DISTANCE),
    (BRACKET_LENGTH - CHAMFER_DISTANCE, BRACKET_WIDTH),
    (CHAMFER_DISTANCE, BRACKET_WIDTH),
    (0, BRACKET_WIDTH - CHAMFER_DISTANCE),
    (0, FILLET_RADIUS),
    s3d.arc(center=(FILLET_RADIUS, FILLET_RADIUS), r=FILLET_RADIUS, start=180, end=270),
])
base = s3d.extrude("Bracket", outline, BRACKET_THICKNESS)
rib = s3d.at(s3d.extrude("Rib", s3d.rect(RIB_THICKNESS, SLOT_WIDTH), RIB_HEIGHT), x=slot_start, y=SLOT_WIDTH / 2)
s3d.join(base, rib)
base_area = BRACKET_LENGTH * BRACKET_WIDTH - SLOT_LENGTH * SLOT_WIDTH
rib_area = RIB_THICKNESS * SLOT_WIDTH
bottom_area = base_area + rib_area
bottom_center_x = (BRACKET_LENGTH * BRACKET_WIDTH * (BRACKET_LENGTH / 2) - SLOT_LENGTH * SLOT_WIDTH * (slot_start + SLOT_LENGTH / 2) + rib_area * slot_start) / bottom_area
bottom_center_y = (BRACKET_LENGTH * BRACKET_WIDTH * (BRACKET_WIDTH / 2) - SLOT_LENGTH * SLOT_WIDTH * (SLOT_WIDTH / 2) + rib_area * (SLOT_WIDTH / 2)) / bottom_area
s3d.hole(base, HOLE_DIAMETER, on=[(bottom_center_x - HOLE_SPACING_X / 2, bottom_center_y + HOLE_OFFSET_Y), (bottom_center_x + HOLE_SPACING_X / 2, bottom_center_y + HOLE_OFFSET_Y)])
s3d.transform(base, x=-BRACKET_LENGTH / 2, y=-BRACKET_WIDTH / 2)