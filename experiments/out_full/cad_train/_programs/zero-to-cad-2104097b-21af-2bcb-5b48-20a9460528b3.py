import sand3d as s3d

OUTER_LENGTH = 70.0
OUTER_WIDTH = 50.0
OUTER_HEIGHT = 30.0
WALL_THICKNESS = 2.0
LID_THICKNESS = 2.5
FLANGE_WIDTH = 5.0
FLANGE_HOLE_DIAMETER = 3.0
PCB_LENGTH = 60.0
PCB_WIDTH = 40.0
PCB_HEIGHT = 5.0
CHAMFER_SIZE = 0.5
TAB_WIDTH = 8.0
TAB_DEPTH = 12.0
TAB_HEIGHT = 4.0

flange_length = OUTER_LENGTH + 2 * FLANGE_WIDTH
flange_outer_width = OUTER_WIDTH + 2 * FLANGE_WIDTH
cutter_extra = WALL_THICKNESS + LID_THICKNESS + TAB_HEIGHT
hole_spacing_x = OUTER_LENGTH / 2 - FLANGE_WIDTH / 2
hole_spacing_y = OUTER_WIDTH / 2 - FLANGE_WIDTH / 2
flange = s3d.box("Enclosure", flange_length, flange_outer_width, FLANGE_WIDTH)
s3d.hole(flange, FLANGE_HOLE_DIAMETER, on=s3d.grid(2, 2, 2 * hole_spacing_x, 2 * hole_spacing_y))
s3d.chamfer(flange, CHAMFER_SIZE, edges="bottom")

base = s3d.box("Base", OUTER_LENGTH, OUTER_WIDTH, OUTER_HEIGHT)
s3d.at(base, z=FLANGE_WIDTH)
s3d.join(flange, base)
cavity_length = OUTER_LENGTH - 2 * WALL_THICKNESS
cavity_width = OUTER_WIDTH - 2 * WALL_THICKNESS
cavity_depth = OUTER_HEIGHT + cutter_extra - FLANGE_WIDTH
cavity = s3d.box("Base cavity", cavity_length, cavity_width, cavity_depth)
s3d.at(cavity, z=FLANGE_WIDTH)
s3d.cut(flange, cavity)
pcb_recess_depth = min(PCB_HEIGHT, FLANGE_WIDTH - WALL_THICKNESS)
recess = s3d.box("PCB recess", PCB_LENGTH, PCB_WIDTH, pcb_recess_depth)
s3d.at(recess, z=FLANGE_WIDTH - pcb_recess_depth)
s3d.cut(flange, recess)

tab_x = OUTER_LENGTH / 2 - WALL_THICKNESS - TAB_WIDTH / 2
tab = s3d.box("Hinge tab", TAB_WIDTH, TAB_DEPTH, TAB_HEIGHT)
s3d.at(tab, x=tab_x, z=OUTER_HEIGHT)
s3d.join(flange, tab)

lid = s3d.box("Lid", OUTER_LENGTH, OUTER_WIDTH, LID_THICKNESS)
s3d.at(lid, z=OUTER_HEIGHT)
lid_inner = s3d.box("Lid cavity", cavity_length, cavity_width, LID_THICKNESS + cutter_extra)
s3d.at(lid_inner, z=OUTER_HEIGHT)
s3d.cut(lid, lid_inner)
pocket_length = TAB_WIDTH + 0.5
pocket_width = TAB_DEPTH + 0.5
pocket_depth = TAB_HEIGHT + 0.5
pocket = s3d.box("Tab pocket", pocket_length, pocket_width, pocket_depth)
s3d.at(pocket, x=tab_x, z=OUTER_HEIGHT)
s3d.cut(lid, pocket)
s3d.join(flange, lid)