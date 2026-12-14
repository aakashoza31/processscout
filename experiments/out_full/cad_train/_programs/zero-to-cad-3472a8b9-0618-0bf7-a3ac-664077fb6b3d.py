import sand3d as s3d

LENGTH = 90
WIDTH = 30
THICKNESS = 5
OUTER_FILLET_RADIUS = 1
SLOT_LENGTH = 20
SLOT_WIDTH = 5
SLOT_SPACING = 12
SLOT_OFFSET = 5
HOLE_DIAMETER = 4
HOLE_DEPTH = THICKNESS - 0.8
HOLE_SPACING = 25
HOLE_OFFSET = 10
CHAMFER_DISTANCE = 0.3

plate = s3d.extrude("Base", s3d.rect(LENGTH, WIDTH, r=OUTER_FILLET_RADIUS), THICKNESS)
s3d.chamfer(plate, CHAMFER_DISTANCE, edges="top bottom", angle=45)
slots = s3d.extrude("Slot", s3d.slot(SLOT_LENGTH, SLOT_WIDTH), THICKNESS * 1.2)
slot_frames_top = s3d.grid(7, 1, SLOT_SPACING).move(y=WIDTH / 2 - SLOT_WIDTH / 2 - 1).move(x=SLOT_OFFSET - LENGTH / 2 + 3 * SLOT_SPACING)
slot_frames_bottom = s3d.grid(7, 1, SLOT_SPACING).move(y=-WIDTH / 2 + SLOT_WIDTH / 2 + 1).move(x=SLOT_OFFSET - LENGTH / 2 + 3 * SLOT_SPACING)
slots = s3d.at(slots, on=[*slot_frames_top, *slot_frames_bottom])
s3d.cut(plate, slots)
s3d.hole(plate, HOLE_DIAMETER, depth=HOLE_DEPTH, on=s3d.grid(3, 1, HOLE_SPACING).move(x=HOLE_OFFSET - LENGTH / 2 + HOLE_SPACING))