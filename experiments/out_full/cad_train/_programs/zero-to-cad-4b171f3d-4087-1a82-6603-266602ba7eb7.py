import sand3d as s3d

OUTER_DIAMETER = 80.0
HUB_DIAMETER = 30.0
IMPELLER_THICKNESS = 12.0
BLADE_LENGTH = 25.0
BLADE_WIDTH = 8.0
BLADE_THICKNESS = 4.0
BLADE_COUNT = 6
HOLE_DIAMETER = 4.0
HOLE_PITCH = 30.0
HOLE_RADIUS = (HUB_DIAMETER + OUTER_DIAMETER) / 4.0
CHAMFER_DISTANCE = 1.0

impeller = s3d.cylinder("Impeller", OUTER_DIAMETER, IMPELLER_THICKNESS)
blade = s3d.extrude("blade", s3d.rect(BLADE_WIDTH, BLADE_THICKNESS), BLADE_LENGTH)
blades = s3d.at(blade, on=s3d.ring(BLADE_COUNT, HUB_DIAMETER / 2), z=0)
s3d.join(impeller, blades)
s3d.hole(impeller, HOLE_DIAMETER, on=s3d.ring(12, HOLE_RADIUS))
s3d.chamfer(impeller, CHAMFER_DISTANCE, edges="top")