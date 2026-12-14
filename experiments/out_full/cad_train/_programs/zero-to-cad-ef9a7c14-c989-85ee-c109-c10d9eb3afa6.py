import sand3d as s3d
OUTER_DIAMETER = 80.0
INNER_DIAMETER = 60.0
BELLOWS_HEIGHT = 60.0
CORRUGATION_COUNT = 6
SLOT_COUNT = 12
SLOT_WIDTH = 5.0
SLOT_HEIGHT_FACTOR = 0.7
FILLET_RADIUS = 0.8
BASE_THICKNESS = 5.0
BASE_EXTRA_DIAMETER = 5.0
BOLT_HOLE_DIAMETER = 5.0
BOLT_HOLE_SPACING = 30.0
BOLT_HOLE_COUNT = 4
inner_radius = INNER_DIAMETER / 2
outer_radius = OUTER_DIAMETER / 2
wall_thickness = outer_radius - inner_radius
corrugation_height = BELLOWS_HEIGHT / CORRUGATION_COUNT
slot_height = corrugation_height * SLOT_HEIGHT_FACTOR
base_diameter = OUTER_DIAMETER + BASE_EXTRA_DIAMETER
bellows = s3d.revolve("Bellows", [(inner_radius, 5), (outer_radius, 10), (inner_radius, 15), (outer_radius, 20), (inner_radius, 25), (outer_radius, 30), (inner_radius, 35), (outer_radius, 40), (inner_radius, 45), (outer_radius, 50), (inner_radius, 55), (outer_radius, 60), (inner_radius, 65), (0, 65), (0, 5)])
s3d.cut(bellows, s3d.at(s3d.box("SlotCutter", SLOT_WIDTH, slot_height, wall_thickness), x=outer_radius - wall_thickness / 2, z=BASE_THICKNESS + BELLOWS_HEIGHT / 2, on=s3d.ring(SLOT_COUNT, 0)))
s3d.soften(bellows, FILLET_RADIUS, angle=50)
base = s3d.cylinder("Base", base_diameter, BASE_THICKNESS)
s3d.hole(base, BOLT_HOLE_DIAMETER, on=s3d.grid(2, 2, BOLT_HOLE_SPACING, BOLT_HOLE_SPACING))
s3d.join(bellows, base)