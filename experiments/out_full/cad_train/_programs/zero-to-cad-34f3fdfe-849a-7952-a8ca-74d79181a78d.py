import sand3d as s3d

COVER_WIDTH = 80.0
COVER_HEIGHT = 100.0
COVER_THICKNESS = 2.0
MARGIN = 5.0
SLOT_WIDTH = 4.0
SLOT_SPACING = 6.0
SLOT_HEIGHT = COVER_HEIGHT - 2 * MARGIN
CHAMFER_DIST = 0.3
HOLE_DIAMETER = 5.0
HOLE_OFFSET = 10.0
KNURL_PITCH = 8.0
KNURL_DEPTH = 0.6
KNURL_WIDTH = 1.2

plate = s3d.extrude("CoverPlate", s3d.rect(COVER_WIDTH, COVER_HEIGHT, chamfer=CHAMFER_DIST), COVER_THICKNESS)
s3d.hole(plate, HOLE_DIAMETER, on=[(-COVER_WIDTH / 2 + HOLE_OFFSET, -COVER_HEIGHT / 2 + HOLE_OFFSET), (COVER_WIDTH / 2 - HOLE_OFFSET, -COVER_HEIGHT / 2 + HOLE_OFFSET), (COVER_WIDTH / 2 - HOLE_OFFSET, COVER_HEIGHT / 2 - HOLE_OFFSET), (-COVER_WIDTH / 2 + HOLE_OFFSET, COVER_HEIGHT / 2 - HOLE_OFFSET)])
slot_pitch = SLOT_WIDTH + SLOT_SPACING
num_slots = int((COVER_WIDTH - 2 * MARGIN + SLOT_SPACING) // slot_pitch)
slot_start_x = -COVER_WIDTH / 2 + MARGIN + SLOT_WIDTH / 2
slot_frames = s3d.grid(num_slots, 1, slot_pitch).move(x=slot_start_x + (num_slots - 1) * slot_pitch / 2)
s3d.pocket(plate, s3d.rect(SLOT_WIDTH, SLOT_HEIGHT), depth=COVER_THICKNESS, on=slot_frames)
