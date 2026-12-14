import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_DEPTH = 60.0
PLATE_THICKNESS = 6.0
POCKET_OUTER_WIDTH = 40.0
POCKET_OUTER_DEPTH = 30.0
POCKET_DEPTH = 4.0
POCKET_WALL = 0.8
HOLE_PITCH_X = 20.0
HOLE_PITCH_Y = 20.0
NUM_HOLES_X = 3
NUM_HOLES_Y = 2
HOLE_DIAMETER = 5.0
SLOT_LENGTH = 15.0
SLOT_WIDTH = 4.0
CHAMFER_SIZE = 0.5
RIB_HEIGHT = 2.0
RIB_WIDTH = 6.0
RIB_SPACING = 10.0

plate = s3d.box("plate", PLATE_WIDTH, PLATE_DEPTH, PLATE_THICKNESS)
s3d.chamfer(plate, CHAMFER_SIZE, angle=45)
rib_length = PLATE_DEPTH - 2 * RIB_SPACING
rib_x = PLATE_WIDTH / 2 - RIB_WIDTH / 2
ribs = s3d.at(s3d.box("side rib", RIB_WIDTH, rib_length, RIB_HEIGHT), x=-rib_x, z=PLATE_THICKNESS)
right_rib = s3d.at(s3d.copy(ribs), x=rib_x)
s3d.join(plate, ribs, right_rib)
pocket_outer = s3d.at(s3d.box("pocket surround", POCKET_OUTER_WIDTH, POCKET_OUTER_DEPTH, RIB_HEIGHT), z=PLATE_THICKNESS)
pocket_inner_width = POCKET_OUTER_WIDTH - 2 * POCKET_WALL
pocket_inner_depth = POCKET_OUTER_DEPTH - 2 * POCKET_WALL
pocket_inner = s3d.at(s3d.box("pocket opening", pocket_inner_width, pocket_inner_depth, RIB_HEIGHT * 2), z=PLATE_THICKNESS)
s3d.cut(pocket_outer, pocket_inner)
s3d.join(plate, pocket_outer)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(NUM_HOLES_X, NUM_HOLES_Y, HOLE_PITCH_X, HOLE_PITCH_Y))
slot = s3d.at(s3d.box("slot cutter", SLOT_LENGTH, SLOT_WIDTH, PLATE_THICKNESS + RIB_HEIGHT), y=HOLE_PITCH_Y / 2, z=PLATE_THICKNESS / 2)
s3d.cut(plate, slot)