import sand3d as s3d

OUTER_WIDTH = 80.0
OUTER_HEIGHT = 40.0
LENGTH = 100.0
WALL_THICKNESS = 2.0
CHAMFER_SIZE = 0.5
HOLE_DIAMETER = 5.0
HOLE_SPACING = 20.0
END_MARGIN = 10.0
TAB_WIDTH = 30.0
TAB_THICKNESS = 3.0
TAB_LENGTH = 20.0
RIB_HEIGHT = 5.0
RIB_THICKNESS = 2.0

PROFILE_WIDTH = OUTER_WIDTH - WALL_THICKNESS
HOLE_COUNT = int((LENGTH - 2 * END_MARGIN) // HOLE_SPACING) + 1
ACTUAL_SPACING = (LENGTH - 2 * END_MARGIN) / (HOLE_COUNT - 1)
C = CHAMFER_SIZE

wall_profile = s3d.poly([(0, WALL_THICKNESS + C), (0, OUTER_HEIGHT - C), (-C, OUTER_HEIGHT), (-LENGTH + C, OUTER_HEIGHT), (-LENGTH, OUTER_HEIGHT - C), (-LENGTH, WALL_THICKNESS + C), (-LENGTH + C, WALL_THICKNESS), (-C, WALL_THICKNESS)])
wall = s3d.extrude("wall", wall_profile, PROFILE_WIDTH)
wall = s3d.transform(wall, ry=90, x=-31.5, y=-19.25)

rib = s3d.box("rib", RIB_THICKNESS, RIB_HEIGHT, LENGTH)
rib = s3d.at(rib, x=2 - 31.5, y=2 - 19.25, z=0)

tab = s3d.box("tab", TAB_WIDTH, TAB_THICKNESS, TAB_LENGTH)
tab = s3d.at(tab, x=-31.5, y=-19.25, z=LENGTH)
s3d.join(wall, rib, tab)

hole_frames = s3d.grid(1, HOLE_COUNT, 0, ACTUAL_SPACING, on=s3d.Frame((PROFILE_WIDTH / 2 - 31.5, END_MARGIN - 19.25, END_MARGIN), normal=(1, 0, 0), up=(0, 0, 1)))
s3d.hole(wall, HOLE_DIAMETER, depth=PROFILE_WIDTH + 2 * WALL_THICKNESS, on=hole_frames)