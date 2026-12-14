import sand3d as s3d
BRACKET_LENGTH = 80.0
BRACKET_WIDTH = 30.0
BRACKET_THICKNESS = 8.0
GUSSET_HEIGHT = 20.0
GUSSET_DEPTH = 12.0
HOLE_DIAMETER = 6.0
HOLE_SPACING_X = 12.0
HOLE_SPACING_Y = 20.0
EDGE_CHAMFER = 1.0
RIB_HEIGHT = 5.0
RIB_WIDTH = 10.0
RIB_LENGTH = 40.0
base = s3d.box("Bracket", BRACKET_LENGTH, BRACKET_WIDTH, BRACKET_THICKNESS)
base = s3d.at(base, x=-10, y=-2.5)
rib = s3d.box("Rib", RIB_LENGTH, RIB_WIDTH, RIB_HEIGHT)
rib = s3d.at(rib, x=30, y=12.5, z=BRACKET_THICKNESS)
s3d.join(base, rib)
hole_frames = [s3d.Frame((18, 0, 0.5), normal=(0, 1, 0), up=(0, 0, 1)), s3d.Frame((30, 0, 0.5), normal=(0, 1, 0), up=(0, 0, 1)), s3d.Frame((42, 0, 0.5), normal=(0, 1, 0), up=(0, 0, 1))]
s3d.hole(base, HOLE_DIAMETER, on=hole_frames)
s3d.chamfer(base, EDGE_CHAMFER)