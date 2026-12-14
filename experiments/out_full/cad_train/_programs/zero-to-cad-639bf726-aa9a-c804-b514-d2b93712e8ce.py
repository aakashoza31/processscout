import sand3d as s3d

PANEL_WIDTH = 80
PANEL_LENGTH = 100
PANEL_THICKNESS = 4
RIB_WIDTH = 12
RIB_HEIGHT = 2
HOLE_DIAMETER = 3
HOLES_PER_ROW = 8
HOLE_SPACING_X = 10
ROW_SPACING = 15
CHAMFER_SIZE = 1
SLOT_WIDTH = 4

panel = s3d.extrude("Panel", s3d.rect(PANEL_WIDTH, PANEL_LENGTH, chamfer=CHAMFER_SIZE), PANEL_THICKNESS)
rail_width = (RIB_WIDTH - SLOT_WIDTH) / 2
rail_offset = SLOT_WIDTH / 2 + rail_width / 2
rails = s3d.at(s3d.extrude("Rails", s3d.rect(rail_width, PANEL_LENGTH), RIB_HEIGHT), z=PANEL_THICKNESS)
s3d.join(panel, s3d.at(s3d.copy(rails), x=-rail_offset), s3d.at(rails, x=rail_offset))
s3d.hole(panel, HOLE_DIAMETER, depth=PANEL_THICKNESS + RIB_HEIGHT, on=s3d.grid(HOLES_PER_ROW, 2, HOLE_SPACING_X, ROW_SPACING))