import sand3d as s3d

OUTER_WIDTH = 80.0
OUTER_HEIGHT = 70.0
WALL_THICKNESS = 5.0
HOUSING_LENGTH = 100.0
MOUNT_HOLE_DIA = 6.0
MOUNT_HOLE_SPACING = 30.0
NUM_FINS = 6
FIN_HEIGHT = 20.0
FIN_THICKNESS = 3.0
FIN_DEPTH = 10.0
SPLIT_GAP = 0.5

INNER_WIDTH = OUTER_WIDTH - 2 * WALL_THICKNESS
INNER_HEIGHT = OUTER_HEIGHT - 2 * WALL_THICKNESS
FIN_SPACING = (INNER_HEIGHT - NUM_FINS * FIN_HEIGHT) / (NUM_FINS + 1)
CUTTER_EXTRA = WALL_THICKNESS
FIN_X_CENTER = OUTER_WIDTH / 2 + FIN_DEPTH / 2

housing = s3d.extrude("Housing", s3d.rect(OUTER_WIDTH, OUTER_HEIGHT), HOUSING_LENGTH)
cavity = s3d.extrude("Cavity cutter", s3d.rect(INNER_WIDTH, INNER_HEIGHT), HOUSING_LENGTH + CUTTER_EXTRA, both=True)
cavity = s3d.at(cavity, z=HOUSING_LENGTH / 2)
s3d.cut(housing, cavity)

fins = []
for i in range(NUM_FINS):
    y = -INNER_HEIGHT / 2 + FIN_SPACING + FIN_HEIGHT / 2 + i * (FIN_HEIGHT + FIN_SPACING)
    fin = s3d.box("Cooling fin", FIN_DEPTH, FIN_THICKNESS, FIN_HEIGHT)
    fins.append(s3d.at(fin, x=FIN_X_CENTER, y=0, z=y - FIN_HEIGHT / 2))
s3d.join(housing, fins)

groove_y = OUTER_HEIGHT / 2 - WALL_THICKNESS / 2 - WALL_THICKNESS / 2 - CUTTER_EXTRA / 2
groove = s3d.box("Split groove cutter", SPLIT_GAP, WALL_THICKNESS + CUTTER_EXTRA, HOUSING_LENGTH)
groove = s3d.at(groove, y=groove_y, z=HOUSING_LENGTH / 2)
s3d.cut(housing, groove)