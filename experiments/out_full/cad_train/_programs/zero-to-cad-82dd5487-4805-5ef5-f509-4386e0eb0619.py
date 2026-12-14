import sand3d as s3d

GEAR_OUTER_DIAMETER = 80.0
GEAR_INNER_RADIUS = 30.0
GEAR_THICKNESS = 10.0
TOOTH_COUNT = 26
TOOTH_DEPTH = 8.0
TOOTH_TIP_EXTENSION = 1.0
SLOT_WIDTH = 6.0
SLOT_LENGTH = GEAR_INNER_RADIUS * 2.0
CHAMFER_SIZE = 0.5

gear = s3d.extrude("Gear", s3d.circle(GEAR_OUTER_DIAMETER), GEAR_THICKNESS)
s3d.hole(gear, GEAR_INNER_RADIUS * 2.0)
tooth_width = (GEAR_OUTER_DIAMETER / 2.0 * 3.14 / 180.0) * (360.0 / TOOTH_COUNT * 0.6)
tooth = s3d.extrude("tooth", s3d.rect(TOOTH_DEPTH + TOOTH_TIP_EXTENSION, tooth_width), GEAR_THICKNESS)
tooth = s3d.at(tooth, x=GEAR_OUTER_DIAMETER / 2.0 - TOOTH_DEPTH / 2.0 + TOOTH_TIP_EXTENSION / 2.0)
teeth = s3d.at(tooth, on=s3d.ring(TOOTH_COUNT, 0.0))
s3d.join(gear, teeth)
s3d.pocket(gear, s3d.rect(SLOT_LENGTH, SLOT_WIDTH), depth=GEAR_THICKNESS, on=gear.face("top"))