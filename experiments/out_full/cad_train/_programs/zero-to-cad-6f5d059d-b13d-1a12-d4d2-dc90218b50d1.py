import sand3d as s3d
import math

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 8.0
CORNER_RADIUS = 5.0
CENTRAL_HOLE_DIAMETER = 20.0
SLOT_LENGTH = 30.0
SLOT_WIDTH = 5.0
SLOT_DEPTH = 8.0
SLOT_OFFSET = 15.0
CHAMFER_SIZE = 1.0

arc_center_y = -(PLATE_WIDTH / 2 + CORNER_RADIUS) - ((PLATE_LENGTH / 2) ** 2 - (PLATE_WIDTH / 2 + CORNER_RADIUS) ** 2) / (2 * CORNER_RADIUS)
arc_radius = PLATE_WIDTH / 2 + CORNER_RADIUS - arc_center_y
arc_end_angle = math.degrees(math.atan2(PLATE_WIDTH / 2 - arc_center_y, PLATE_LENGTH / 2))
plate = s3d.extrude("Plate", s3d.poly([(-PLATE_LENGTH / 2, -PLATE_WIDTH / 2), (PLATE_LENGTH / 2, -PLATE_WIDTH / 2), (PLATE_LENGTH / 2, PLATE_WIDTH / 2), s3d.arc(center=(0, arc_center_y), r=arc_radius, start=arc_end_angle, end=180-arc_end_angle)]), PLATE_THICKNESS)
s3d.chamfer(plate, CHAMFER_SIZE, edges="all")
s3d.hole(plate, CENTRAL_HOLE_DIAMETER)
slots = s3d.extrude("slot", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), SLOT_DEPTH + CHAMFER_SIZE)
slots = s3d.at(slots, z=-CHAMFER_SIZE)
s3d.cut(plate, slots)
vertical_slots = s3d.extrude("vertical slot", s3d.rect(SLOT_WIDTH, SLOT_LENGTH), SLOT_DEPTH + CHAMFER_SIZE)
vertical_slots = s3d.at(vertical_slots, z=-CHAMFER_SIZE)
vertical_slots = s3d.at(vertical_slots, x=SLOT_OFFSET)
s3d.cut(plate, vertical_slots)
