import sand3d as s3d

KNOB_WIDTH = 80.0
KNOB_HEIGHT = 30.0
BASE_THICKNESS = 5.0
FLANGE_EXTENSION = 15.0
WALL_THICKNESS = 2.0
D_HOLE_RADIUS = 6.0
D_HOLE_FLAT = 4.0
SLOT_WIDTH = 3.0
SLOT_LENGTH = 20.0
FILLET_RADIUS = 2.0
CHAMFER_DIST = 0.5

flange_center_y = KNOB_HEIGHT / 2 - FLANGE_EXTENSION / 2
slot_first_center_y = flange_center_y + (-FLANGE_EXTENSION / 2 + SLOT_LENGTH / 2)
slot_second_center_y = slot_first_center_y - SLOT_LENGTH
cut_extra_depth = FILLET_RADIUS + CHAMFER_DIST
cutter_depth = BASE_THICKNESS + WALL_THICKNESS + cut_extra_depth

base = s3d.box("Knob", KNOB_WIDTH, KNOB_HEIGHT, BASE_THICKNESS)
flange = s3d.at(s3d.box("Flange", KNOB_WIDTH, FLANGE_EXTENSION, WALL_THICKNESS), y=flange_center_y, z=BASE_THICKNESS)
s3d.join(base, flange)

slot_cutter = s3d.at(s3d.box("Slot cutter", SLOT_WIDTH, SLOT_LENGTH, WALL_THICKNESS), z=BASE_THICKNESS - WALL_THICKNESS)
first_slot = s3d.at(s3d.copy(slot_cutter), y=slot_first_center_y)
second_slot = s3d.at(s3d.copy(slot_cutter), y=slot_second_center_y)
s3d.cut(base, first_slot, second_slot)
s3d.delete(slot_cutter)

hole_rectangle = s3d.at(s3d.box("D hole rectangle", D_HOLE_FLAT, 2 * D_HOLE_RADIUS, cutter_depth), z=BASE_THICKNESS + WALL_THICKNESS - cutter_depth)
hole_round = s3d.at(s3d.cylinder("D hole round", 2 * D_HOLE_RADIUS, cutter_depth), x=D_HOLE_FLAT / 2, z=BASE_THICKNESS + WALL_THICKNESS - cutter_depth)
s3d.join(hole_rectangle, hole_round)
s3d.cut(base, hole_rectangle)

s3d.fillet(base, FILLET_RADIUS, edges="bottom")
s3d.chamfer(base, CHAMFER_DIST, edges="top")