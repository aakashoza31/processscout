import sand3d as s3d

BRACKET_LENGTH = 80.0
BRACKET_WIDTH = 30.0
BRACKET_THICKNESS = 8.0
GUIDE_WIDTH = 12.0
GUIDE_DEPTH = 6.0
BEARING_DIAMETER = 15.0
BEARING_CLEARANCE = 0.5
BEARING_DEPTH = 5.0
BOSS_DIAMETER = 8.0
BOSS_HEIGHT = 6.0
BOSS_HOLE_DIAMETER = 4.0
BOSS_OFFSET_Y = 8.0
BOSS_SPACING_X = BRACKET_LENGTH / 3.0
RIB_HEIGHT = 3.0
RIB_THICKNESS = 2.0
RIB_SPACING = 20.0
CHAMFER_SIZE = 1.0

base = s3d.at(s3d.box("Bracket", BRACKET_LENGTH, BRACKET_WIDTH, BRACKET_THICKNESS), z=RIB_HEIGHT)
channel_length = BRACKET_LENGTH - 20.0
channel = s3d.at(s3d.box("Guide channel cutter", channel_length, GUIDE_WIDTH, GUIDE_DEPTH + BRACKET_THICKNESS), z=RIB_HEIGHT - (GUIDE_DEPTH + BRACKET_THICKNESS) / 2)
s3d.cut(base, channel)
s3d.chamfer(base, CHAMFER_SIZE, edges="side")
bearing_radius = BEARING_DIAMETER / 2.0 + BEARING_CLEARANCE
bearing = s3d.at(s3d.cylinder("Bearing seat cutter", 2 * bearing_radius, BEARING_DEPTH + BRACKET_THICKNESS), z=RIB_HEIGHT + BRACKET_THICKNESS - BEARING_DEPTH / 2.0 + BRACKET_THICKNESS / 2.0 - (BEARING_DEPTH + BRACKET_THICKNESS) / 2.0)
s3d.cut(base, bearing)
boss_y = BRACKET_WIDTH / 2.0 - BOSS_OFFSET_Y
boss_on = s3d.grid(3, 1, BOSS_SPACING_X).move(y=boss_y)
bosses = s3d.at(s3d.cylinder("Mounting bosses", BOSS_DIAMETER, BOSS_HEIGHT), on=boss_on, z=RIB_HEIGHT + BRACKET_THICKNESS)
s3d.join(base, bosses)
s3d.hole(base, BOSS_HOLE_DIAMETER, on=boss_on)
rib_count = int(BRACKET_LENGTH / RIB_SPACING)
ribs = s3d.at(s3d.box("Underside ribs", RIB_THICKNESS, BRACKET_WIDTH - 2 * BOSS_OFFSET_Y, RIB_HEIGHT), on=s3d.grid(rib_count, 1, RIB_SPACING))
s3d.join(base, ribs)