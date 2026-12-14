import sand3d as s3d

OVERALL_HEIGHT = 200
LEFT_RAIL_WIDTH = 16
SHOULDER_HEIGHT = 50
ARM_LENGTH = 100
DEPTH = 50
OPENING_BOTTOM = 66
OPENING_TOP = 134
OPENING_LEFT = LEFT_RAIL_WIDTH
OPENING_RIGHT = 100
HOLE_DIAMETER = 20
HOLE_RADIUS = HOLE_DIAMETER / 2
HOLE_AXIS_HEIGHT = DEPTH / 2
HOLE_DEPTH = OVERALL_HEIGHT + 2

outline = s3d.poly([(-58, -100), (-58, 100), (-42, 100), (-42, 50), (58, 50), (58, -50), (-42, -50), (-42, -100)])
part = s3d.extrude("Bracket", outline, DEPTH)
opening = s3d.box("OpeningTool", OPENING_RIGHT - OPENING_LEFT, OPENING_TOP - OPENING_BOTTOM, DEPTH + 2)
opening = s3d.at(opening, x=(OPENING_LEFT + OPENING_RIGHT) / 2 - 58, y=(OPENING_BOTTOM + OPENING_TOP) / 2 - 100, z=-1)
part = s3d.cut(part, opening)
s3d.hole(part, HOLE_DIAMETER, depth=HOLE_DEPTH, on=[s3d.Frame((-32, -34, HOLE_AXIS_HEIGHT), normal=(0, 1, 0)), s3d.Frame((-32, 34, HOLE_AXIS_HEIGHT), normal=(0, 1, 0))])
