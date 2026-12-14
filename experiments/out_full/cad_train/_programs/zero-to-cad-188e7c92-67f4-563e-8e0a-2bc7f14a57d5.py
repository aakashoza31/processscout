import sand3d as s3d
STRIP_LENGTH = 100.0
STRIP_WIDTH = 30.0
STRIP_THICKNESS = 5.0
SLOT_LENGTH = 12.0
SLOT_WIDTH = 4.0
SLOT_SPACING = 15.0
SLOT_OFFSET_Y = 5.0
HOLE_DIAMETER = 5.0
CBORE_DIAMETER = 8.0
CBORE_DEPTH = 3.0
FILLET_RADIUS = 2.0
NUM_SLOTS = 5
plate = s3d.extrude("strip", s3d.rect(STRIP_LENGTH, STRIP_WIDTH, r=FILLET_RADIUS), STRIP_THICKNESS)
slot = s3d.extrude("slot", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), STRIP_THICKNESS * 2)
slot_frames = [s3d.Frame((x, y, 0)) for x, y in [(-42.5, -5.0), (-27.5, 5.0), (-12.5, -5.0), (2.5, 5.0), (17.5, -5.0)]]
s3d.cut(plate, s3d.at(slot, on=slot_frames))
s3d.hole(plate, HOLE_DIAMETER, on=[(-30.0, 0), (30.0, 0)], cbore=(CBORE_DIAMETER, CBORE_DEPTH))