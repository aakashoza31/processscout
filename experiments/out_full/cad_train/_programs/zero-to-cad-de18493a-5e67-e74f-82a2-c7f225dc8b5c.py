import sand3d as s3d

OVERALL_WIDTH = 80.0
OVERALL_HEIGHT = 50.0
THICKNESS = 8.0
SLOT_WIDTH = 5.0
SLOT_LENGTH = 12.0
SLOT_OFFSET = 4.0
BAFFLE_THICKNESS = 2.0
BAFFLE_HEIGHT = 6.0
BAFFLE_WIDTH = 60.0
HOLE_DIA = 4.0
HOLE_SPACING = 20.0
CHAMFER_SIZE = 0.8

plate = s3d.extrude("Plate", s3d.ellipse(OVERALL_WIDTH, OVERALL_HEIGHT), THICKNESS)
top = plate.face("top")
s3d.pocket(plate, s3d.rect(SLOT_LENGTH, SLOT_WIDTH), depth=THICKNESS, on=s3d.grid(2, 1, OVERALL_WIDTH - 2 * SLOT_OFFSET, on=top))
s3d.pocket(plate, s3d.rect(SLOT_LENGTH, SLOT_WIDTH), depth=THICKNESS, on=s3d.grid(1, 2, 0, OVERALL_HEIGHT - 2 * SLOT_OFFSET, on=top))
s3d.hole(plate, HOLE_DIA, on=s3d.grid(2, 1, HOLE_SPACING))
s3d.chamfer(plate, CHAMFER_SIZE, edges="pocket.side", angle=40.11)