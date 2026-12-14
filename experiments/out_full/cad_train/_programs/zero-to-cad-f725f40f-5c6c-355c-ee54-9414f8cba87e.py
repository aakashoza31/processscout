import sand3d as s3d

PLATE_WIDTH = 80
PLATE_DEPTH = 60
PLATE_THICKNESS = 6
WEB_WIDTH = 30
WEB_DEPTH = 40
WEB_THICKNESS = 2
HOLE_DIAMETER = 8
HOLE_PITCH_X = 15
HOLE_PITCH_Y = 20
NUM_HOLES_X = 5
NUM_HOLES_Y = 2
SLOT_LENGTH_FACTOR = 0.9
CHAMFER_SIZE = 1
NOTCH_WIDTH = 12
NOTCH_DEPTH = 8

plate = s3d.extrude("plate", s3d.poly([(-39, -30), (39, -30), (40, -29), (40, 29), (39, 30), (-39, 30), (-40, 29), (-40, -29)]), PLATE_THICKNESS)
notch_tool = s3d.at(s3d.extrude("notch", s3d.rect(NOTCH_DEPTH, NOTCH_WIDTH), PLATE_THICKNESS + 2 * NOTCH_DEPTH), x=-PLATE_WIDTH / 2 + NOTCH_DEPTH / 2, z=-NOTCH_DEPTH)
s3d.cut(plate, notch_tool)
pocket = s3d.at(s3d.extrude("web_pocket", s3d.rect(WEB_WIDTH, WEB_DEPTH), PLATE_THICKNESS - WEB_THICKNESS), z=WEB_THICKNESS)
s3d.cut(plate, pocket)
s3d.hole(plate, HOLE_DIAMETER / 2, on=s3d.grid(NUM_HOLES_X, NUM_HOLES_Y, HOLE_PITCH_X, HOLE_PITCH_Y))
slot_width = HOLE_DIAMETER * 0.6
slot_length = HOLE_PITCH_X * SLOT_LENGTH_FACTOR
slots = s3d.at(s3d.extrude("slots", s3d.slot(slot_length, slot_width), PLATE_THICKNESS + 2 * NOTCH_DEPTH), on=s3d.grid(NUM_HOLES_X - 1, 1, HOLE_PITCH_X), z=-NOTCH_DEPTH)
s3d.cut(plate, slots)
