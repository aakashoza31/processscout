import sand3d as s3d

PLATE_HALF_WIDTH = 200.025
PLATE_HALF_LENGTH = 292.1
PLATE_THICKNESS = 3.175
CYLINDER_RADIUS = 3.175
CYLINDER_DEPTH = 25.4

plate = s3d.box("Plate", 2 * PLATE_HALF_WIDTH, 2 * PLATE_HALF_LENGTH, PLATE_THICKNESS)
boss_profile = s3d.circle(2 * CYLINDER_RADIUS)
negative_boss = s3d.at(s3d.extrude("MirroredExtrusion", boss_profile, CYLINDER_DEPTH, both=True), x=-PLATE_HALF_WIDTH, y=-PLATE_HALF_LENGTH-CYLINDER_DEPTH/2, rx=90)
positive_boss = s3d.at(s3d.extrude("MirroredExtrusion", boss_profile, CYLINDER_DEPTH, both=True), x=-PLATE_HALF_WIDTH, y=PLATE_HALF_LENGTH+CYLINDER_DEPTH/2, rx=90)
s3d.join(plate, negative_boss, positive_boss)