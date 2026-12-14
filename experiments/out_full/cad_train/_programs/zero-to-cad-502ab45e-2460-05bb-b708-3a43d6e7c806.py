import sand3d as s3d
OUTER_DIAMETER = 80.0
INNER_DIAMETER = 60.0
BELLOWS_HEIGHT = 40.0
NUM_CORRUGATIONS = 6
SLOT_WIDTH = 4.0
SLOT_LENGTH = 20.0
WALL_THICKNESS = (OUTER_DIAMETER - INNER_DIAMETER) / 2
SLOT_DEPTH = WALL_THICKNESS * 0.9
CHAMFER_SIZE = 1.0
STEP = BELLOWS_HEIGHT / (2 * NUM_CORRUGATIONS)
# Meridional outline: alternating inner and outer corrugation radii at equal axial steps.
PROFILE_POINTS = [(0, 0), (30, 0), (40, STEP), (30, 2*STEP), (40, 3*STEP), (30, 4*STEP), (40, 5*STEP), (30, 6*STEP), (40, 7*STEP), (30, 8*STEP), (40, 9*STEP), (30, 10*STEP), (40, 11*STEP), (30, BELLOWS_HEIGHT), (0, BELLOWS_HEIGHT)]
bellows = s3d.revolve("Bellows", s3d.poly(PROFILE_POINTS, chamfer=CHAMFER_SIZE))
bellows = s3d.transform(bellows, rx=-90, x=-0.0243, y=-BELLOWS_HEIGHT / 2, z=OUTER_DIAMETER / 2 - 0.9608)
slot = s3d.box("slot cutter", SLOT_WIDTH, SLOT_DEPTH + WALL_THICKNESS, SLOT_LENGTH)
slot = s3d.at(slot, z=BELLOWS_HEIGHT / 2 - SLOT_LENGTH / 2)
s3d.cut(bellows, s3d.at(slot, on=s3d.ring(12, 35)))