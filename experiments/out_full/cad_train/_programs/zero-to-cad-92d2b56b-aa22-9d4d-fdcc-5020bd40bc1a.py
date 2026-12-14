import sand3d as s3d

LONG_ARM_LENGTH = 80.0
SHORT_ARM_LENGTH = 50.0
ARM_WIDTH = 20.0
WALL_THICKNESS = 2.0
BRACKET_DEPTH = 10.0
INNER_CORNER_RADIUS = 5.0
HOLE_DIAMETER = 5.0
HOLE_ROWS = 3
HOLE_COLS = 2
EDGE_CLEARANCE = 4.0

Y_SPACING = (SHORT_ARM_LENGTH - 2 * EDGE_CLEARANCE) / (HOLE_ROWS - 1)
Z_SPACING = (BRACKET_DEPTH - 2 * EDGE_CLEARANCE) / (HOLE_COLS - 1)
PROFILE_HEIGHT = SHORT_ARM_LENGTH + ARM_WIDTH

profile = s3d.poly([
    (-40, -35),
    (40, -35),
    (40, -15),
    (15, -15),
    s3d.arc(center=(15, -10), r=INNER_CORNER_RADIUS, start=-90, end=-180),
    (10, 35),
    (-40, 35),
])
bracket = s3d.extrude("LBracket", profile, BRACKET_DEPTH)
holes = s3d.grid(HOLE_ROWS, HOLE_COLS, Y_SPACING, Z_SPACING, on=s3d.Frame(origin=(0, -25, 5), normal=(1, 0, 0), up=(0, 0, 1)))
s3d.hole(bracket, HOLE_DIAMETER, on=holes)