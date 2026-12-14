import sand3d as s3d
COVER_WIDTH = 90.0
COVER_HEIGHT = 70.0
COVER_THICKNESS = 6.0
CORNER_RADIUS = 5.0
CHAMFER_DISTANCE = 1.0
VENT_HOLE_DIAMETER = 4.0
VENT_GRID_ROWS = 5
VENT_GRID_COLS = 7
VENT_MARGIN = 10.0
RIB_DEPTH = 1.5
RIB_SPACING = 20.0
BOSS_DIAMETER = 12.0
BOSS_DEPTH = 4.0
BOSS_OFFSET_X = 15.0
BOSS_HOLE_DIAMETER = 4.0
DOME_RADIUS = 12.0
DOME_HEIGHT = 8.0
DOME_OVERLAP = 0.5
cover = s3d.extrude("Cover", s3d.rect(COVER_WIDTH, COVER_HEIGHT, r=CORNER_RADIUS), COVER_THICKNESS)
s3d.chamfer(cover, CHAMFER_DISTANCE, edges="top", angle=30)
s3d.hole(cover, VENT_HOLE_DIAMETER, on=s3d.grid(VENT_GRID_COLS, VENT_GRID_ROWS, (COVER_WIDTH - 2 * VENT_MARGIN) / (VENT_GRID_COLS - 1), (COVER_HEIGHT - 2 * VENT_MARGIN) / (VENT_GRID_ROWS - 1)), depth=COVER_THICKNESS)
rib_profile = s3d.rect(COVER_WIDTH - 2 * RIB_SPACING, RIB_DEPTH)
s3d.pocket(cover, rib_profile, depth=RIB_DEPTH, on=s3d.Frame((0, 0, 0), normal=(0, 0, -1)))
rib_profile_y = s3d.rect(RIB_DEPTH, COVER_HEIGHT - 2 * RIB_SPACING)
s3d.pocket(cover, rib_profile_y, depth=RIB_DEPTH, on=s3d.Frame((0, 0, 0), normal=(0, 0, -1)))
boss_x = -COVER_WIDTH / 2 + BOSS_OFFSET_X
s3d.hole(cover, BOSS_DIAMETER, on=(boss_x, 0), depth=BOSS_DEPTH)
s3d.hole(cover, BOSS_HOLE_DIAMETER, on=(boss_x, 0), depth=COVER_THICKNESS)
dome = s3d.at(s3d.cylinder("Dome", DOME_RADIUS * 2, DOME_HEIGHT), x=0, y=0, z=COVER_THICKNESS - DOME_OVERLAP)
s3d.join(cover, dome)