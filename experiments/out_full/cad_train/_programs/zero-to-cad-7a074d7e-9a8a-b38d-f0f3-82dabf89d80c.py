import sand3d as s3d
BRACKET_WIDTH = 60
BRACKET_HEIGHT = 40
BRACKET_THICKNESS = 8
SLOT_WIDTH = 6
SLOT_LENGTH = 50
SLOT_ANGLE = 45
HOLE_DIAMETER = 5
HOLE_EDGE_CLEARANCE = 5
FILLET_RADIUS = 1.0
CHAMFER_DISTANCE = 1
RIB_THICKNESS = 2
RIB_HEIGHT = 6
RIB_OFFSET = 4
TAB_WIDTH = 15
TAB_HEIGHT = 8
TAB_THICKNESS = 4
base = s3d.extrude("Bracket", s3d.rect(BRACKET_WIDTH, BRACKET_HEIGHT, r=FILLET_RADIUS), BRACKET_THICKNESS)
slot_tool = s3d.at(s3d.extrude("slot tool", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), BRACKET_THICKNESS + 2), z=-1, rz=-SLOT_ANGLE)
s3d.cut(base, slot_tool)
hole_y = BRACKET_HEIGHT / 2 - HOLE_EDGE_CLEARANCE
hole_spacing = (BRACKET_WIDTH - 2 * HOLE_EDGE_CLEARANCE) / 4
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(3, 1, hole_spacing).move(y=hole_y))
rib = s3d.box("rib", BRACKET_WIDTH - 2 * RIB_OFFSET, RIB_THICKNESS, RIB_HEIGHT)
s3d.join(base, rib)
tab = s3d.at(s3d.box("tab", TAB_WIDTH, TAB_HEIGHT, TAB_THICKNESS), z=BRACKET_THICKNESS)
s3d.join(base, tab)
s3d.chamfer(base, CHAMFER_DISTANCE, edges="top")