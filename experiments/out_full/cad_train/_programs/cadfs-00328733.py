import sand3d as s3d
import math

OUTER_RADIUS = 50.0
OPENING_RADIUS = 25.0
SLOT_WIDTH = 10.0
SLOT_HALF_WIDTH = SLOT_WIDTH / 2
SLOT_INTERSECTION_Y = math.sqrt(OPENING_RADIUS**2 - SLOT_HALF_WIDTH**2)
SLOT_END_Y = SLOT_INTERSECTION_Y + 10.0
MOUNTING_HOLE_RADIUS = 5.0
MOUNTING_HOLE_OFFSET = 37.5
THICKNESS = 10.0

plate = s3d.cylinder("Plate", OUTER_RADIUS * 2, THICKNESS)
s3d.hole(plate, OPENING_RADIUS * 2)
extension = s3d.extrude("Slot extension cutter", s3d.rect(SLOT_WIDTH, SLOT_END_Y - SLOT_INTERSECTION_Y), THICKNESS)
extension = s3d.at(extension, y=(SLOT_INTERSECTION_Y + SLOT_END_Y) / 2)
other_extension = s3d.transform(s3d.copy(extension), mirror="y")
s3d.cut(plate, extension, other_extension)
s3d.hole(plate, MOUNTING_HOLE_RADIUS * 2, on=[s3d.Frame((-MOUNTING_HOLE_OFFSET, 0, 0)), s3d.Frame((MOUNTING_HOLE_OFFSET, 0, 0))])