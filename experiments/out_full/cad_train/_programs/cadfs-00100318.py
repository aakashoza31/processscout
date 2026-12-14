import sand3d as s3d

OUTER_RADIUS = 112.0
ROOT_RADIUS = 90.0
THICKNESS = 25.0
TOOTH_COUNT = 10
CENTER_HOLE_RADIUS = 25.0
BOLT_HOLE_RADIUS = 15.0
BOLT_CIRCLE_RADIUS = 56.9

plate = s3d.cylinder("Gear", 2 * ROOT_RADIUS, THICKNESS)
tooth = s3d.extrude("Tooth", s3d.poly([(-30.78, 84.58), (-25.9, 109.0), (25.9, 109.0), (30.78, 84.58)]), THICKNESS)
teeth = s3d.at(tooth, on=s3d.ring(TOOTH_COUNT, 0, start=0))
s3d.join(plate, teeth)
s3d.hole(plate, 2 * CENTER_HOLE_RADIUS)
s3d.hole(plate, 2 * BOLT_HOLE_RADIUS, on=s3d.ring(5, BOLT_CIRCLE_RADIUS, start=90))