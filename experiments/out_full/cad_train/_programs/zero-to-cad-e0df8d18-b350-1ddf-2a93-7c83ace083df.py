import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 50.0
BASE_THICKNESS = 10.0
LOFT_HEIGHT = 12.0
BOTTOM_SLOT_WIDTH = 20.0
BOTTOM_SLOT_HEIGHT = 8.0
TOP_SLOT_WIDTH = 30.0
TOP_SLOT_HEIGHT = 12.0
FILLET_RADIUS = 1.0
VENT_SLOT_LENGTH = 6.0
VENT_SLOT_WIDTH = 2.0
VENT_SPACING = 4.0
VENT_EDGE_MARGIN = 5.0

base = s3d.extrude("Base", s3d.rect(BASE_LENGTH, BASE_WIDTH, r=FILLET_RADIUS), BASE_THICKNESS)
bottom = s3d.at(s3d.rect(BOTTOM_SLOT_WIDTH, BOTTOM_SLOT_HEIGHT), z=0)
top = s3d.at(s3d.ellipse(TOP_SLOT_WIDTH, TOP_SLOT_HEIGHT), z=LOFT_HEIGHT)
slot_tool = s3d.loft("LoftSlotCutter", bottom, top)
s3d.cut(base, slot_tool)

vent_pitch = VENT_SLOT_LENGTH + VENT_SPACING
vent_count = int((BASE_LENGTH - 2 * VENT_EDGE_MARGIN) // vent_pitch)
vent_tool = s3d.extrude("VentCutter", s3d.rect(VENT_SLOT_LENGTH, VENT_SLOT_WIDTH), BASE_THICKNESS + 2)
vents = s3d.at(vent_tool, on=s3d.grid(vent_count, 1, vent_pitch).move(x=-2, y=BASE_WIDTH / 2 - VENT_EDGE_MARGIN), z=-1)
s3d.cut(base, vents)