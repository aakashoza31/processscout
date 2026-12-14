import sand3d as s3d
import math

WIDTH = 80.0
DEPTH = 60.0
THICKNESS = 4.0
SLOT_WIDTH = 20.0
SLOT_HEIGHT = 6.0
CENTER_HOLE_DIAMETER = 12.0
CHAMFER = 2.0
HOLE_OFFSET = 10.0
FLAT_DIAMETER = 4.0
SINK_DIAMETER = 8.0
SINK_ANGLE = 82.0

plate = s3d.extrude("Plate", s3d.rect(WIDTH, DEPTH, chamfer=CHAMFER), THICKNESS)
s3d.hole(plate, CENTER_HOLE_DIAMETER)
slot_x = -WIDTH / 2 + SLOT_WIDTH / 2 + 5.0
s3d.pocket(plate, s3d.rect(SLOT_WIDTH, SLOT_HEIGHT), depth=THICKNESS, on=s3d.Frame((slot_x, 0, THICKNESS)))
hole_frames = s3d.grid(2, 2, WIDTH - 2 * HOLE_OFFSET, DEPTH - 2 * HOLE_OFFSET)
s3d.hole(plate, FLAT_DIAMETER, csk=(SINK_DIAMETER, SINK_ANGLE), on=hole_frames)