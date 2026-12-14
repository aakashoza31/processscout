import sand3d as s3d

OUTER_RADIUS = 76.2
BORE_RADIUS = 22.225
PLATE_THICKNESS = 6.35
EDGE_CHAMFER = 5.08
SLOT_COUNT = 10
SLOT_WIDTH = 6.35
SLOT_INNER_RADIUS = 29.0
SLOT_OUTER_RADIUS = 67.0
SLOT_LENGTH = SLOT_OUTER_RADIUS - SLOT_INNER_RADIUS
SLOT_MID_RADIUS = (SLOT_INNER_RADIUS + SLOT_OUTER_RADIUS) / 2.0
STEM_RADIUS = 6.35
STEM_LENGTH = 50.8
BOLT_RADIUS = 5.588
BOLT_OFFSET = 57.15
CUT_DEPTH = PLATE_THICKNESS + 4.0

plate = s3d.at(s3d.cylinder("plate", OUTER_RADIUS * 2, PLATE_THICKNESS), z=STEM_LENGTH)
top = plate.face("top")
s3d.hole(plate, BORE_RADIUS * 2, on=top)
slot_frames = s3d.ring(SLOT_COUNT, SLOT_MID_RADIUS, on=top)
s3d.pocket(plate, s3d.slot(SLOT_LENGTH + SLOT_WIDTH, SLOT_WIDTH), depth=CUT_DEPTH, on=slot_frames)
bolt_frames = s3d.ring(2, BOLT_OFFSET, start=-45, on=top)
s3d.hole(plate, BOLT_RADIUS * 2, on=bolt_frames)
stem = s3d.at(s3d.cylinder("stem", STEM_RADIUS * 2, STEM_LENGTH), z=0)
s3d.join(plate, stem)
s3d.chamfer(plate, EDGE_CHAMFER, angle=25)
