import sand3d as s3d

FLANGE_WIDTH = 80.0
FLANGE_HEIGHT = 60.0
FLANGE_THICKNESS = 8.0
CENTRAL_CUT_WIDTH = 30.0
CENTRAL_CUT_HEIGHT = 20.0
SLOT_LENGTH = 20.0
SLOT_WIDTH = 5.0
BOLT_CIRCLE_DIAMETER = 50.0
HEX_FLAT_TO_FLAT = 8.0
CHAMFER_DISTANCE = 1.0

plate = s3d.extrude("flange", s3d.rect(FLANGE_WIDTH, FLANGE_HEIGHT), FLANGE_THICKNESS)
s3d.pocket(plate, s3d.rect(CENTRAL_CUT_WIDTH, CENTRAL_CUT_HEIGHT), depth=FLANGE_THICKNESS)
slot_frames = [s3d.Frame((-FLANGE_WIDTH / 2 + SLOT_LENGTH / 2, 0, FLANGE_THICKNESS)), s3d.Frame((FLANGE_WIDTH / 2 - SLOT_LENGTH / 2, 0, FLANGE_THICKNESS))]
s3d.pocket(plate, s3d.rect(SLOT_LENGTH, SLOT_WIDTH), depth=FLANGE_THICKNESS, on=slot_frames)
hex_radius = HEX_FLAT_TO_FLAT / (2 * (3**0.5 / 2))
hex_polygon_radius = hex_radius / 2
hex_frames = s3d.ring(6, BOLT_CIRCLE_DIAMETER / 2, on=s3d.Frame((0, 0, FLANGE_THICKNESS)))
s3d.pocket(plate, s3d.polygon(6, 2 * hex_polygon_radius), depth=FLANGE_THICKNESS / 2, on=hex_frames)
s3d.chamfer(plate, CHAMFER_DISTANCE, edges="side")