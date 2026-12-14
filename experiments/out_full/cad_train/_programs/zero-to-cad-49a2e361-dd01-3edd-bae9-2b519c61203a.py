import sand3d as s3d

PLATE_LENGTH = 100.0
PLATE_WIDTH = 80.0
PLATE_THICKNESS = 10.0
CORNER_CHAMFER = 4.0
BOSS_RADIUS = 15.0
BOSS_HEIGHT = 3.0
CENTRAL_HOLE_DIAMETER = 30.0
CENTRAL_HOLE_DEPTH = 6.0
POCKET_RADIUS = 20.0
POCKET_DEPTH = 2.0
SLOT_WIDTH = 6.0
SLOT_LENGTH = 20.0
NUM_SLOTS_PER_EDGE = 4
EDGE_INSET = 8.0
CHAMFER_SIZE = 0.5

plate = s3d.extrude("plate", s3d.poly([(-PLATE_LENGTH / 2 + CORNER_CHAMFER, -PLATE_WIDTH / 2), (PLATE_LENGTH / 2 - CORNER_CHAMFER, -PLATE_WIDTH / 2), (PLATE_LENGTH / 2, -PLATE_WIDTH / 2 + CORNER_CHAMFER), (PLATE_LENGTH / 2, PLATE_WIDTH / 2 - CORNER_CHAMFER), (PLATE_LENGTH / 2 - CORNER_CHAMFER, PLATE_WIDTH / 2), (-PLATE_LENGTH / 2 + CORNER_CHAMFER, PLATE_WIDTH / 2), (-PLATE_LENGTH / 2, PLATE_WIDTH / 2 - CORNER_CHAMFER), (-PLATE_LENGTH / 2, -PLATE_WIDTH / 2 + CORNER_CHAMFER)]), PLATE_THICKNESS)
horizontal = s3d.at(s3d.extrude("slot cutter", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), 2 * PLATE_THICKNESS), z=-PLATE_THICKNESS / 2)
horizontal_pitch = (PLATE_LENGTH - 2 * EDGE_INSET - NUM_SLOTS_PER_EDGE * SLOT_LENGTH) / (NUM_SLOTS_PER_EDGE - 1) + SLOT_LENGTH
horizontal_frames = s3d.grid(NUM_SLOTS_PER_EDGE, 1, horizontal_pitch).move(y=PLATE_WIDTH / 2 - EDGE_INSET - SLOT_WIDTH / 2) + s3d.grid(NUM_SLOTS_PER_EDGE, 1, horizontal_pitch).move(y=-(PLATE_WIDTH / 2 - EDGE_INSET - SLOT_WIDTH / 2))
s3d.cut(plate, s3d.at(horizontal, on=horizontal_frames))
vertical_pitch = (PLATE_WIDTH - 2 * EDGE_INSET - NUM_SLOTS_PER_EDGE * SLOT_LENGTH) / (NUM_SLOTS_PER_EDGE - 1) + SLOT_LENGTH
vertical_frames = s3d.grid(NUM_SLOTS_PER_EDGE, 1, vertical_pitch, on=s3d.Frame((PLATE_LENGTH / 2 - EDGE_INSET - SLOT_WIDTH / 2, 0, 0)).turn(rz=90)) + s3d.grid(NUM_SLOTS_PER_EDGE, 1, vertical_pitch, on=s3d.Frame((-(PLATE_LENGTH / 2 - EDGE_INSET - SLOT_WIDTH / 2), 0, 0)).turn(rz=90))
vertical_cutter = s3d.at(s3d.extrude("vertical slot cutter", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), 2 * PLATE_THICKNESS), z=-PLATE_THICKNESS / 2)
s3d.cut(plate, s3d.at(vertical_cutter, on=vertical_frames))
s3d.hole(plate, CENTRAL_HOLE_DIAMETER, depth=CENTRAL_HOLE_DEPTH, on=plate.face("top"))
s3d.pocket(plate, s3d.circle(2 * POCKET_RADIUS), depth=POCKET_DEPTH, on=plate.face("top"))
s3d.chamfer(plate, CHAMFER_SIZE, edges="side", angle=89)
