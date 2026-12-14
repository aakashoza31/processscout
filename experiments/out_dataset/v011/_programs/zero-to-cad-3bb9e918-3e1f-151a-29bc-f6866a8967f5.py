import sand3d as s3d

OUTER_DIAMETER = 40
WALL_THICKNESS = 4
INNER_DIAMETER = OUTER_DIAMETER - 2 * WALL_THICKNESS
OVERALL_LENGTH = 70
RIB_THICKNESS = 3
RIB_WIDTH = 6
RIB_LENGTH = OVERALL_LENGTH * 0.8
NUM_RIBS = 4
MOUNTING_CHAMFER = 2
MOUNTING_HOLE_DIAMETER = 4
MOUNTING_HOLE_SPACING = 15
FLANGE_THICKNESS = 6
FLANGE_OVERLAP = 0.5

body = s3d.at(s3d.tube("Body", OUTER_DIAMETER, INNER_DIAMETER, OVERALL_LENGTH), z=OVERALL_LENGTH * 0.3)
rib = s3d.box("Rib", RIB_THICKNESS, RIB_WIDTH, RIB_LENGTH)
ribs = s3d.at(rib, on=s3d.ring(NUM_RIBS, OUTER_DIAMETER / 2 - RIB_THICKNESS / 2), z=0)
s3d.join(body, ribs)

half_width = OUTER_DIAMETER / 2
corner = MOUNTING_CHAMFER
flange_profile = s3d.poly([
    (-half_width + corner, -half_width),
    (half_width - corner, -half_width),
    (half_width, -half_width + corner),
    (half_width, half_width - corner),
    (half_width - corner, half_width),
    (-half_width + corner, half_width),
    (-half_width, half_width - corner),
    (-half_width, -half_width + corner),
])
flange = s3d.extrude("Flange", flange_profile, FLANGE_THICKNESS)
flange = s3d.at(flange, z=OVERALL_LENGTH + OVERALL_LENGTH * 0.3 - FLANGE_OVERLAP)
s3d.join(body, flange)
s3d.hole(body, MOUNTING_HOLE_DIAMETER, depth=FLANGE_THICKNESS + WALL_THICKNESS / 10, on=s3d.grid(2, 1, MOUNTING_HOLE_SPACING).move(z=OVERALL_LENGTH + OVERALL_LENGTH * 0.3 - FLANGE_OVERLAP + FLANGE_THICKNESS))