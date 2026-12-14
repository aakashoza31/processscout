import sand3d as s3d

CHANNEL_LENGTH = 80.0
OUTER_WIDTH = 40.0
OUTER_HEIGHT = 30.0
WALL_THICKNESS = 2.0
CHAMFER_DIST = 1.0
INLET_WIDTH = 30.0
OUTLET_WIDTH = 20.0
GROOVE_DEPTH = 1.0
BOSS_DIAMETER = 12.0
BOSS_HEIGHT = 8.0
BOSS_HOLE_DIAMETER = 4.0
BOSS_CLEARANCE = 0.5
HOLE_DIAMETER = 4.0
HOLE_SPACING = 15.0
HOLE_ROWS = 2
HOLE_COLS = 2
CUTTER_OVERRUN = WALL_THICKNESS * 2

channel = s3d.box("Channel", CHANNEL_LENGTH, OUTER_WIDTH, OUTER_HEIGHT)
s3d.chamfer(channel, CHAMFER_DIST, angle=30)
cavity = s3d.at(s3d.box("Cavity", CHANNEL_LENGTH - 2 * WALL_THICKNESS, OUTER_WIDTH - 2 * WALL_THICKNESS, OUTER_HEIGHT - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(channel, cavity)
groove_start = s3d.Frame((-CHANNEL_LENGTH / 2 + WALL_THICKNESS - CUTTER_OVERRUN, 0, -GROOVE_DEPTH), normal=(1, 0, 0), up=(0, 0, 1))
groove_end = s3d.Frame((CHANNEL_LENGTH / 2 - WALL_THICKNESS + CUTTER_OVERRUN, 0, -GROOVE_DEPTH), normal=(1, 0, 0), up=(0, 0, 1))
groove = s3d.loft("Tapered groove", s3d.at(s3d.rect(INLET_WIDTH, OUTER_HEIGHT - 2 * WALL_THICKNESS), on=groove_start), s3d.at(s3d.rect(OUTLET_WIDTH, OUTER_HEIGHT - 2 * WALL_THICKNESS), on=groove_end))
s3d.cut(channel, groove)
boss_bottom = OUTER_HEIGHT - BOSS_HEIGHT - BOSS_CLEARANCE
s3d.join(channel, s3d.at(s3d.cylinder("Mounting boss", BOSS_DIAMETER, BOSS_HEIGHT), z=boss_bottom))
s3d.hole(channel, BOSS_HOLE_DIAMETER, depth=BOSS_HEIGHT + CUTTER_OVERRUN)
side_pattern = s3d.grid(HOLE_ROWS, HOLE_COLS, HOLE_SPACING, HOLE_SPACING, on=s3d.Frame((0, 0, OUTER_HEIGHT / 2), normal=(1, 0, 0), up=(0, 0, 1)))
s3d.hole(channel, HOLE_DIAMETER, on=side_pattern)