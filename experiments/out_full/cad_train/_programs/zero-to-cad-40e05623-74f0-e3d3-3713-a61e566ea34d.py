import sand3d as s3d

OVERALL_DIAMETER = 80
COVER_THICKNESS = 10
SHELL_THICKNESS = 2
OUTER_CHAMFER = 1
BOSS_DIAMETER = 10
BOSS_HEIGHT = 5
BOSS_HOLE_DIAMETER = 4
BOSS_SPACING = 30
NUM_BOSSES_X = 2
NUM_BOSSES_Y = 2
VENT_HOLE_DIAMETER = 6
VENT_ROWS = 3
VENT_COLS = 3
VENT_SPACING = 20

cover = s3d.cylinder("Cover", OVERALL_DIAMETER, COVER_THICKNESS)
s3d.chamfer(cover, OUTER_CHAMFER, edges="top bottom", angle=30)
cavity_radius = OVERALL_DIAMETER / 2 - SHELL_THICKNESS
cavity_height = COVER_THICKNESS - 2 * SHELL_THICKNESS
cavity = s3d.cylinder("Shell cavity", 2 * cavity_radius, cavity_height)
cavity = s3d.chamfer(cavity, OUTER_CHAMFER, edges="top bottom", angle=30)
cavity = s3d.at(cavity, z=SHELL_THICKNESS)
s3d.cut(cover, cavity)
s3d.hole(cover, VENT_HOLE_DIAMETER, depth=COVER_THICKNESS + 2 * OUTER_CHAMFER, on=s3d.grid(VENT_COLS, VENT_ROWS, VENT_SPACING, VENT_SPACING))
bosses = s3d.at(s3d.cylinder("Mounting boss", BOSS_DIAMETER, BOSS_HEIGHT), on=s3d.grid(NUM_BOSSES_X, NUM_BOSSES_Y, BOSS_SPACING, BOSS_SPACING))
s3d.join(cover, bosses)
s3d.hole(cover, BOSS_HOLE_DIAMETER, depth=COVER_THICKNESS + 2 * OUTER_CHAMFER, on=s3d.grid(NUM_BOSSES_X, NUM_BOSSES_Y, BOSS_SPACING, BOSS_SPACING))