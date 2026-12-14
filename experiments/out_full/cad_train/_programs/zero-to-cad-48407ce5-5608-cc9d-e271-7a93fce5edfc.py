import sand3d as s3d

OUTER_WIDTH = 80.0
OUTER_HEIGHT = 80.0
HOUSING_LENGTH = 60.0
INNER_DIAMETER = 30.0
WALL_MARGIN = 5.0
SET_SCREW_DIAMETER = 5.0
POCKET_WIDTH = 12.0
POCKET_DEPTH = 6.0
POCKET_THICKNESS = 8.0
NUM_POCKETS = 4
REAR_FILLET_RADIUS = 3.0
CHAMFER_DISTANCE = 2.0

housing = s3d.box("Housing", OUTER_WIDTH, OUTER_HEIGHT, HOUSING_LENGTH)
s3d.hole(housing, INNER_DIAMETER)
# The pocket openings are spaced evenly along the vertical axis of the +X face.
pocket_spacing = (HOUSING_LENGTH - 2 * WALL_MARGIN - POCKET_DEPTH) / (NUM_POCKETS - 1)
pocket_centres = [-HOUSING_LENGTH / 2 + WALL_MARGIN + POCKET_DEPTH / 2 + i * pocket_spacing for i in range(NUM_POCKETS)]
pocket_tool = s3d.box("Pocket cutter", POCKET_THICKNESS + 2 * CHAMFER_DISTANCE, POCKET_WIDTH, POCKET_DEPTH)
pockets = s3d.at(pocket_tool, x=OUTER_WIDTH / 2 - POCKET_THICKNESS + (POCKET_THICKNESS + 2 * CHAMFER_DISTANCE) / 2, z=HOUSING_LENGTH / 2 + pocket_centres[0])
# Cut the four face pockets from repeated placements.
for pocket_z in pocket_centres[1:]:
    extra = s3d.at(s3d.copy(pocket_tool), x=OUTER_WIDTH / 2 - POCKET_THICKNESS + (POCKET_THICKNESS + 2 * CHAMFER_DISTANCE) / 2, z=HOUSING_LENGTH / 2 + pocket_z)
    pockets = s3d.join(pockets, extra)
s3d.cut(housing, pockets)
s3d.chamfer(housing, CHAMFER_DISTANCE, angle=30)
s3d.fillet(housing, REAR_FILLET_RADIUS, edges="bottom")