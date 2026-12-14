import sand3d as s3d

OUTER_DIAMETER = 80
WALL_THICKNESS = 5
CORRUGATION_AMPLITUDE = 6
BELLOWS_HEIGHT = 70
CORRUGATION_COUNT = 6
GROOVE_WIDTH = 4
GROOVE_DEPTH = 1.5
FILLET_RADIUS = 0.5
CHAMFER_DISTANCE = 0.4
MOUNT_HOLE_DIAMETER = 4
MOUNT_HOLE_SPACING = 30
SLOT_WIDTH = 10
SLOT_LENGTH = 8

# Radial-height outline: inner folds alternate at equal half-periods; the outer wall is its offset.
segment = BELLOWS_HEIGHT / (2 * CORRUGATION_COUNT)
inner = OUTER_DIAMETER / 2 - WALL_THICKNESS
outer = OUTER_DIAMETER / 2
profile = [(inner, 0), (inner + CORRUGATION_AMPLITUDE, segment), (inner, 2 * segment), (inner + CORRUGATION_AMPLITUDE, 3 * segment), (inner, 4 * segment), (inner + CORRUGATION_AMPLITUDE, 5 * segment), (inner, 6 * segment), (inner + CORRUGATION_AMPLITUDE, 7 * segment), (inner, 8 * segment), (inner + CORRUGATION_AMPLITUDE, 9 * segment), (inner, 10 * segment), (inner + CORRUGATION_AMPLITUDE, 11 * segment), (inner, 12 * segment)]
profile += [(r + WALL_THICKNESS, z) for r, z in profile[::-1]]
bellows = s3d.revolve("Bellows", profile)
s3d.chamfer(bellows, CHAMFER_DISTANCE, angle=1)
groove_radius = inner + WALL_THICKNESS / 2
groove_tool = s3d.at(s3d.cylinder("Groove cutter", 2 * (groove_radius - GROOVE_DEPTH / 2), GROOVE_WIDTH + 2 * FILLET_RADIUS), y=BELLOWS_HEIGHT / 2, z=-(GROOVE_WIDTH + 2 * FILLET_RADIUS) / 2 + GROOVE_WIDTH / 2)
s3d.cut(bellows, groove_tool)
slot_tool = s3d.at(s3d.box("Slot cutter", SLOT_WIDTH, SLOT_LENGTH, WALL_THICKNESS + 2 * CHAMFER_DISTANCE), x=outer - WALL_THICKNESS / 2, z=-(WALL_THICKNESS + 2 * CHAMFER_DISTANCE) / 2)
s3d.cut(bellows, slot_tool)