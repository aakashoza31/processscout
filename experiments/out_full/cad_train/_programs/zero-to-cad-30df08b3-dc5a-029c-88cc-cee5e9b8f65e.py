import sand3d as s3d
import math

PLATE_SIDE = 60.0
PLATE_THICKNESS = 10.0
CUTOUT_RADIUS = 12.0
HOLE_DIAMETER = 5.0
FILLET_RADIUS = 1.0
ARC_OFFSET = 5.0

arc_center_x = PLATE_SIDE / 2 - ARC_OFFSET / 2
arc_center_y = PLATE_SIDE / 2 - ARC_OFFSET / 2
arc_radius = math.hypot(PLATE_SIDE / 2 + ARC_OFFSET / 2, PLATE_SIDE / 2 - ARC_OFFSET / 2)
arc_start = math.degrees(math.atan2(PLATE_SIDE / 2 - ARC_OFFSET / 2, PLATE_SIDE / 2 + ARC_OFFSET / 2))
arc_end = math.degrees(math.atan2(PLATE_SIDE / 2 + ARC_OFFSET / 2, -PLATE_SIDE / 2 + ARC_OFFSET / 2))
box_height = arc_center_y + arc_radius

outline = s3d.poly([
    (-PLATE_SIDE / 2, -box_height / 2),
    (PLATE_SIDE / 2, -box_height / 2),
    (PLATE_SIDE / 2, PLATE_SIDE - ARC_OFFSET - box_height / 2),
    s3d.arc(center=(arc_center_x - PLATE_SIDE / 2, arc_center_y - box_height / 2), r=arc_radius, start=arc_start, end=arc_end),
    (-PLATE_SIDE / 2, PLATE_SIDE - box_height / 2),
])
plate = s3d.extrude("Plate", outline, PLATE_THICKNESS)
s3d.hole(plate, CUTOUT_RADIUS * 2, on=(0, PLATE_SIDE / 2 - box_height / 2))