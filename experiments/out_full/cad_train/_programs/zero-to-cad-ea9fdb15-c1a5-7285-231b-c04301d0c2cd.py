import sand3d as s3d

LEG_LENGTH = 80.0
LEG_WIDTH = 20.0
BRACKET_DEPTH = 5.0
GUSSET_THICKNESS = BRACKET_DEPTH
HOLE_DIAMETER = 4.2
HOLE_COUNT = 6
EDGE_CLEARANCE = 10.0
SPACING = (LEG_LENGTH - 2 * EDGE_CLEARANCE) / (HOLE_COUNT - 1)
CHAMFER_SIZE = 0.5
SLOT_WIDTH = 6.0
SLOT_LENGTH = 15.0
SLOT_OFFSET = 30.0

bracket = s3d.extrude("Bracket", s3d.poly([(-LEG_LENGTH/2, -LEG_WIDTH/2), (-LEG_WIDTH/2, -LEG_WIDTH/2), (-LEG_WIDTH/2, -LEG_LENGTH/2), (LEG_WIDTH/2, -LEG_LENGTH/2), (LEG_WIDTH/2, -LEG_WIDTH/2), (LEG_LENGTH/2, -LEG_WIDTH/2), (LEG_LENGTH/2, LEG_WIDTH/2), (LEG_WIDTH/2, LEG_WIDTH/2), (LEG_WIDTH/2, LEG_LENGTH/2), (-LEG_WIDTH/2, LEG_LENGTH/2), (-LEG_WIDTH/2, LEG_WIDTH/2), (-LEG_LENGTH/2, LEG_WIDTH/2)]), BRACKET_DEPTH)
s3d.chamfer(bracket, CHAMFER_SIZE, edges="side")
slot_center = LEG_LENGTH / 2 - SLOT_OFFSET
x_slot = s3d.at(s3d.box("XSlot", BRACKET_DEPTH, SLOT_LENGTH, SLOT_WIDTH), x=LEG_LENGTH/2-BRACKET_DEPTH/2, y=slot_center, z=-SLOT_WIDTH/2)
s3d.cut(bracket, x_slot)
y_slot = s3d.at(s3d.box("YSlot", SLOT_WIDTH, BRACKET_DEPTH, SLOT_LENGTH), x=0, y=LEG_LENGTH/2-BRACKET_DEPTH/2, z=slot_center-SLOT_LENGTH/2)
s3d.cut(bracket, y_slot)
x_frames = [s3d.Frame((0, -LEG_LENGTH/2+EDGE_CLEARANCE+i*SPACING, BRACKET_DEPTH/2), normal=(1, 0, 0), up=(0, 0, 1)) for i in range(HOLE_COUNT)]
s3d.hole(bracket, HOLE_DIAMETER, on=x_frames)
y_frames = [s3d.Frame((-LEG_LENGTH/2+EDGE_CLEARANCE+i*SPACING, 0, BRACKET_DEPTH/2), normal=(0, 1, 0), up=(0, 0, 1)) for i in range(HOLE_COUNT)]
s3d.hole(bracket, HOLE_DIAMETER, on=y_frames)