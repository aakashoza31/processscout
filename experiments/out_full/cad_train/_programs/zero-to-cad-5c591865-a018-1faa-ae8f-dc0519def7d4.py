import sand3d as s3d

RAIL_LENGTH = 80.0
RAIL_WIDTH = 30.0
RAIL_HEIGHT = 12.0
GROOVE_WIDTH = 8.0
GROOVE_DEPTH = 4.0
SIDE_CHAMFER = 2.0
HOLE_DIAMETER = 3.0
HOLE_SPACING = 12.0
HOLE_EDGE_OFFSET = 6.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = 5.0
RIB_SPACING = 20.0

hole_center_x = RAIL_WIDTH / 2 - HOLE_EDGE_OFFSET
available_length = RAIL_LENGTH - 2 * HOLE_EDGE_OFFSET
num_holes = int(available_length // HOLE_SPACING) + 1
num_slots = int(RAIL_LENGTH / RIB_SPACING) - 1
slot_width = RIB_SPACING - RIB_THICKNESS

rail = s3d.box("rail", RAIL_WIDTH, RAIL_HEIGHT, RAIL_LENGTH)
s3d.chamfer(rail, SIDE_CHAMFER, angle=45)
groove = s3d.at(s3d.box("groove cutter", GROOVE_WIDTH, RAIL_WIDTH, GROOVE_DEPTH + RAIL_HEIGHT), z=RAIL_LENGTH - GROOVE_DEPTH / 2 - (GROOVE_DEPTH + RAIL_HEIGHT) / 2)
s3d.cut(rail, groove)
s3d.hole(rail, HOLE_DIAMETER, on=s3d.grid(1, num_holes, HOLE_SPACING).move(x=hole_center_x, y=2))
slots = s3d.at(s3d.box("rib slot cutter", slot_width, RAIL_WIDTH + RAIL_WIDTH, RIB_HEIGHT + RAIL_HEIGHT), on=s3d.grid(num_slots, 1, RIB_SPACING))
s3d.cut(rail, slots)