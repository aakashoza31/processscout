import sand3d as s3d

FOOT_HEIGHT = 26.0
FOOT_WIDTH = 20.0
ARM_LENGTH = 60.0
BRACKET_THICKNESS = 8.0
CABLE_SLOT_WIDTH = 12.0
CABLE_SLOT_HEIGHT = 5.0
CABLE_SLOT_DEPTH = 3.0
CHAMFER_DISTANCE = 2.0
HOLE_DIAMETER = 4.0
HOLE_SPACING = 40.0

bracket = s3d.extrude("L bracket", s3d.poly([(-30, -13), (30, -13), (30, -5), (-22, -5), (-22, 13), (-30, 13)]), FOOT_WIDTH)
s3d.chamfer(bracket, CHAMFER_DISTANCE, edges="all")
s3d.hole(bracket, HOLE_DIAMETER, on=s3d.grid(2, 1, HOLE_SPACING).move(y=-9))
s3d.pocket(bracket, s3d.rect(CABLE_SLOT_WIDTH, CABLE_SLOT_HEIGHT), depth=CABLE_SLOT_DEPTH + CHAMFER_DISTANCE, on=s3d.Frame((-26, -9, 0), normal=(0, 0, -1)))