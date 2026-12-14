import sand3d as s3d

OUTER_DIAMETER = 40.0
INNER_DIAMETER = 20.0
COUPLER_LENGTH = 80.0
KEYWAY_WIDTH = 10.0
KEYWAY_DEPTH = (OUTER_DIAMETER - INNER_DIAMETER) / 2 - 2.0
PILOT_HOLE_DIAMETER = 5.0
PILOT_HOLE_OFFSET = 15.0
SET_SCREW_DIAMETER = 6.0
SET_SCREW_DEPTH = 5.0
SLOT_WIDTH = 4.0
SLOT_DEPTH = (OUTER_DIAMETER - INNER_DIAMETER) / 2 - 1.0
POCKET_DIAMETER = 8.0
POCKET_DEPTH = 2.0

outer_radius = OUTER_DIAMETER / 2
inner_radius = INNER_DIAMETER / 2
wall_thickness = outer_radius - inner_radius
base = s3d.cylinder("Coupler", OUTER_DIAMETER, COUPLER_LENGTH)
s3d.hole(base, INNER_DIAMETER)
keyway = s3d.at(s3d.box("keyway", KEYWAY_DEPTH, KEYWAY_WIDTH, COUPLER_LENGTH + 2.0), x=outer_radius - KEYWAY_DEPTH / 2, z=-1.0)
s3d.cut(base, keyway)
pilot = s3d.at(s3d.cylinder("pilot cutter", PILOT_HOLE_DIAMETER, wall_thickness + 0.2), x=inner_radius + 0.1, z=PILOT_HOLE_OFFSET, ry=90)
s3d.cut(base, pilot)
set_screw = s3d.at(s3d.cylinder("set screw cutter", SET_SCREW_DIAMETER, SET_SCREW_DEPTH), y=outer_radius - SET_SCREW_DEPTH / 2, z=0, rx=90)
s3d.cut(base, set_screw)
slots = s3d.at(s3d.box("slot cutter", SLOT_DEPTH, SLOT_WIDTH, COUPLER_LENGTH), x=outer_radius - SLOT_DEPTH / 2, z=-COUPLER_LENGTH / 2, on=s3d.ring(3, 0, angle=120))
s3d.cut(base, slots)
pocket = s3d.at(s3d.cylinder("pocket cutter", POCKET_DIAMETER, POCKET_DEPTH), x=(inner_radius - POCKET_DEPTH / 2) / 2**0.5, y=(inner_radius - POCKET_DEPTH / 2) / 2**0.5)
s3d.cut(base, pocket)