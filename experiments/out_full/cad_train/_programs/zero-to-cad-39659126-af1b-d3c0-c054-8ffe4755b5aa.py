import sand3d as s3d

PLATE_WIDTH = 100
PLATE_DEPTH = 70
PLATE_THICKNESS = 5
RIB_HEIGHT = 2
RIB_WIDTH = 5
HOLE_DIAMETER = 6
HOLE_PITCH_X = 20
HOLE_PITCH_Y = 20
NUM_HOLES_X = 4
NUM_HOLES_Y = 2
BLIND_HOLE_DEPTH = 3
SLOT_LENGTH = 80
SLOT_WIDTH = 8
CHAMFER_SIZE = 0.7

plate = s3d.box("plate", PLATE_WIDTH, PLATE_DEPTH, PLATE_THICKNESS)
rib = s3d.extrude("rib", s3d.rect(PLATE_WIDTH, PLATE_DEPTH), RIB_HEIGHT)
inner = s3d.extrude("rib opening", s3d.rect(PLATE_WIDTH - 2 * RIB_WIDTH, PLATE_DEPTH - 2 * RIB_WIDTH), RIB_HEIGHT)
s3d.cut(rib, inner)
rib = s3d.at(rib, z=PLATE_THICKNESS / 2)
s3d.join(plate, rib)
s3d.hole(plate, HOLE_DIAMETER, depth=BLIND_HOLE_DEPTH, on=s3d.grid(NUM_HOLES_X, NUM_HOLES_Y, HOLE_PITCH_X, HOLE_PITCH_Y).move(z=PLATE_THICKNESS / 2 + RIB_HEIGHT))
slot = s3d.extrude("slot cutter", s3d.slot(SLOT_LENGTH, SLOT_WIDTH), PLATE_THICKNESS + RIB_HEIGHT + BLIND_HOLE_DEPTH)
slot = s3d.at(slot, z=-BLIND_HOLE_DEPTH)
s3d.cut(plate, slot)
s3d.chamfer(plate, CHAMFER_SIZE, edges="top")