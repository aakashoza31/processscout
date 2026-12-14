import sand3d as s3d

TOTAL_WIDTH = 80.0
TOTAL_DEPTH = 80.0
LAYER_THICKNESS = 2.0
LAYER_GAP = 0.5
NUM_LAYERS = 5
FLANGE_THICKNESS = 5.0
FLANGE_WIDTH = 30.0
FLANGE_DEPTH = 30.0
SLOT_WIDTH = 6.0
SLOT_LENGTH = 50.0
SLOT_SPACING_X = 20.0
SLOT_SPACING_Y = 20.0
NUM_SLOTS_X = 2
NUM_SLOTS_Y = 2
MOUNT_HOLE_DIAMETER = 3.0
CHAMFER_DISTANCE = 0.5
EDGE_FRAME = 5.0

STACK_HEIGHT = NUM_LAYERS * LAYER_THICKNESS + (NUM_LAYERS - 1) * LAYER_GAP
TOTAL_HEIGHT = STACK_HEIGHT + FLANGE_THICKNESS
INNER_WIDTH = TOTAL_WIDTH - 2 * EDGE_FRAME
INNER_DEPTH = TOTAL_DEPTH - 2 * EDGE_FRAME
CUTTER_HEIGHT = TOTAL_HEIGHT + 2 * LAYER_THICKNESS

plate = s3d.box("Layered plate", TOTAL_WIDTH, TOTAL_DEPTH, TOTAL_HEIGHT)
gap = s3d.box("Layer gap cutter", INNER_WIDTH, INNER_DEPTH, LAYER_GAP)
plate = s3d.cut(plate, s3d.at(gap, z=LAYER_THICKNESS + LAYER_GAP / 2))
gap = s3d.box("Layer gap cutter", INNER_WIDTH, INNER_DEPTH, LAYER_GAP)
plate = s3d.cut(plate, s3d.at(gap, z=2 * (LAYER_THICKNESS + LAYER_GAP) + LAYER_GAP / 2))
gap = s3d.box("Layer gap cutter", INNER_WIDTH, INNER_DEPTH, LAYER_GAP)
plate = s3d.cut(plate, s3d.at(gap, z=3 * (LAYER_THICKNESS + LAYER_GAP) + LAYER_GAP / 2))
gap = s3d.box("Layer gap cutter", INNER_WIDTH, INNER_DEPTH, LAYER_GAP)
plate = s3d.cut(plate, s3d.at(gap, z=4 * (LAYER_THICKNESS + LAYER_GAP) + LAYER_GAP / 2))

slots = s3d.extrude("Ventilation slot cutter", s3d.rect(SLOT_WIDTH, SLOT_LENGTH), CUTTER_HEIGHT)
plate = s3d.cut(plate, s3d.at(slots, x=-SLOT_SPACING_X / 2, y=-SLOT_SPACING_Y / 2, z=-LAYER_THICKNESS))
slots = s3d.extrude("Ventilation slot cutter", s3d.rect(SLOT_WIDTH, SLOT_LENGTH), CUTTER_HEIGHT)
plate = s3d.cut(plate, s3d.at(slots, x=-SLOT_SPACING_X / 2, y=SLOT_SPACING_Y / 2, z=-LAYER_THICKNESS))
slots = s3d.extrude("Ventilation slot cutter", s3d.rect(SLOT_WIDTH, SLOT_LENGTH), CUTTER_HEIGHT)
plate = s3d.cut(plate, s3d.at(slots, x=SLOT_SPACING_X / 2, y=-SLOT_SPACING_Y / 2, z=-LAYER_THICKNESS))
slots = s3d.extrude("Ventilation slot cutter", s3d.rect(SLOT_WIDTH, SLOT_LENGTH), CUTTER_HEIGHT)
plate = s3d.cut(plate, s3d.at(slots, x=SLOT_SPACING_X / 2, y=SLOT_SPACING_Y / 2, z=-LAYER_THICKNESS))
plate = s3d.chamfer(plate, CHAMFER_DISTANCE, edges="side")