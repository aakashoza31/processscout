import sand3d as s3d

FRAME_WIDTH = 80.0
FRAME_HEIGHT = 40.0
FRAME_THICKNESS = 4.0
HOST_THICKNESS = 6.0
CORNER_RADIUS = 5.0
SCREW_HOLE_DIAMETER = 5.0
SCREW_HOLE_SPACING = 60.0
SCREW_HOLE_OFFSET_Y = 10.0
TAB_WIDTH = 20.0
TAB_HEIGHT = 12.0
TAB_THICKNESS = 2.0
SLOT_WIDTH = 0.8
OVERLAP = 0.5

inner_width = FRAME_WIDTH - 2 * FRAME_THICKNESS
inner_height = FRAME_HEIGHT - 2 * FRAME_THICKNESS
shift_x = (FRAME_WIDTH / 2 - FRAME_THICKNESS + OVERLAP + TAB_WIDTH - FRAME_WIDTH / 2) / 2
frame = s3d.at(s3d.extrude("frame", s3d.rect(FRAME_WIDTH, FRAME_HEIGHT, r=CORNER_RADIUS), HOST_THICKNESS), x=-shift_x, z=HOST_THICKNESS)
opening = s3d.at(s3d.box("opening", inner_width, inner_height, HOST_THICKNESS + 0.01), x=-shift_x, z=HOST_THICKNESS - 0.005)
s3d.cut(frame, opening)
slot = s3d.at(s3d.box("side slot", FRAME_THICKNESS / 2, TAB_HEIGHT, TAB_THICKNESS), x=FRAME_WIDTH / 2 - FRAME_THICKNESS / 4 - shift_x, z=HOST_THICKNESS + HOST_THICKNESS / 2)
s3d.cut(frame, slot)
rail_width = (TAB_THICKNESS - SLOT_WIDTH) / 2
rail_offset_y = SLOT_WIDTH / 2 + rail_width / 2
rail_x = FRAME_WIDTH / 2 - FRAME_THICKNESS + OVERLAP + TAB_WIDTH / 2 - shift_x
rail = s3d.box("tab rail", TAB_WIDTH + 0.2, rail_width, TAB_HEIGHT)
rails = s3d.at(rail, x=rail_x - 0.1, y=rail_offset_y, z=0)
other_rail = s3d.at(s3d.copy(rail), x=rail_x - 0.1, y=-rail_offset_y, z=0)
s3d.join(frame, rails, other_rail)
