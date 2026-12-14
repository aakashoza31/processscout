import sand3d as s3d

OUTER_DIA = 80.0
PLATE_THICKNESS = 8.0
HUB_DIA = 30.0
SHAFT_BORE_DIA = 10.0
SLOT_WIDTH = 5.0
SLOT_LENGTH = 20.0
FILLET_DIM = 1.0
RIB_COUNT = 6
RIB_THICKNESS = 4.0
RIB_DEPTH = 2.0
POCKET_DIA = 8.0
POCKET_DEPTH = 2.0
POCKET_ANGLE = 45.0

plate = s3d.cylinder("Circular plate", OUTER_DIA, PLATE_THICKNESS)
s3d.hole(plate, SHAFT_BORE_DIA)
flare = s3d.cone("bore flare", SHAFT_BORE_DIA + 2 * FILLET_DIM, FILLET_DIM, d2=SHAFT_BORE_DIA)
flare = s3d.at(flare, z=0)
s3d.cut(plate, flare)
slots = s3d.box("slot cutter", SLOT_LENGTH, SLOT_WIDTH, PLATE_THICKNESS)
slots = s3d.at(slots, on=[s3d.Frame((HUB_DIA / 2 + SLOT_LENGTH / 2, 0, 0)), s3d.Frame((-(HUB_DIA / 2 + SLOT_LENGTH / 2), 0, 0)), s3d.Frame((0, HUB_DIA / 2 + SLOT_LENGTH / 2, 0)), s3d.Frame((0, -(HUB_DIA / 2 + SLOT_LENGTH / 2), 0))], z=0)
s3d.cut(plate, slots)
ribs = s3d.box("rib cutter", RIB_THICKNESS, RIB_DEPTH, RIB_DEPTH)
rib_frames = s3d.ring(RIB_COUNT, HUB_DIA / 2 - RIB_THICKNESS)
ribs = s3d.at(ribs, on=rib_frames, z=PLATE_THICKNESS - RIB_DEPTH)
s3d.cut(plate, ribs)
pockets = s3d.cylinder("pocket cutter", POCKET_DIA, POCKET_DEPTH)
pockets = s3d.at(pockets, on=s3d.ring(4, HUB_DIA / 2 + POCKET_DIA / 2, start=POCKET_ANGLE), z=0)
s3d.cut(plate, pockets)