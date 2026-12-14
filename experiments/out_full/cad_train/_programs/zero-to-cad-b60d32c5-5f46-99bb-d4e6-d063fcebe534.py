import sand3d as s3d

OUTER_DIAMETER = 80.0
INNER_DIAMETER = 16.0
PLATE_THICKNESS = 8.0
LUG_RADIUS = 12.0
LUG_HEIGHT = 6.0
FILLET_RADIUS = 0.4
SLOT_WIDTH = 6.0
SLOT_LENGTH = 30.0
SLOT_DEPTH = PLATE_THICKNESS

plate = s3d.cylinder("Base plate", OUTER_DIAMETER, PLATE_THICKNESS)
s3d.hole(plate, INNER_DIAMETER)
lug = s3d.cylinder("Central lug", LUG_RADIUS * 2, LUG_HEIGHT)
s3d.fillet(lug, FILLET_RADIUS, edges="top")
s3d.join(plate, lug)
slot = s3d.extrude("Slot cutter", s3d.rect(SLOT_WIDTH, SLOT_LENGTH), SLOT_DEPTH + PLATE_THICKNESS / 4)
r = OUTER_DIAMETER / 2 - SLOT_LENGTH / 2
slot_frames = [s3d.Frame((r, 0, 0)), s3d.Frame((0, r, 0)), s3d.Frame((-r, 0, 0)), s3d.Frame((0, -r, 0))]
s3d.cut(plate, s3d.at(slot, on=slot_frames, z=PLATE_THICKNESS - SLOT_DEPTH / 2 - (SLOT_DEPTH + PLATE_THICKNESS / 4) / 2))