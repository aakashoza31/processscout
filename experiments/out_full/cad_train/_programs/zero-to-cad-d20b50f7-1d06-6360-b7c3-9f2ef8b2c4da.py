import sand3d as s3d

BLOCK_LENGTH = 80.0
BLOCK_WIDTH = 50.0
BLOCK_HEIGHT = 15.0
WALL_THICKNESS = 3.0
RIB_DEPTH = 4.0
RIB_WIDTH = 4.0
RIB_SPACING = 10.0
HOLE_DIAMETER = 5.0
HOLE_ROWS = 2
HOLE_COLS = 3
HOLE_SPACING_X = 20.0
HOLE_SPACING_Y = 15.0
EDGE_CHAMFER = 0.8

part = s3d.box("part", BLOCK_LENGTH, BLOCK_WIDTH, BLOCK_HEIGHT)
s3d.chamfer(part, EDGE_CHAMFER)
hole_frames = [s3d.Frame((-34.5, 0, -2), normal=(0, 1, 0)), s3d.Frame((-34.5, 0, 13), normal=(0, 1, 0)), s3d.Frame((-14.5, 0, -2), normal=(0, 1, 0)), s3d.Frame((-14.5, 0, 13), normal=(0, 1, 0)), s3d.Frame((5.5, 0, -2), normal=(0, 1, 0)), s3d.Frame((5.5, 0, 13), normal=(0, 1, 0))]
s3d.hole(part, HOLE_DIAMETER, on=hole_frames)
recess = s3d.extrude("recess", s3d.rect(RIB_WIDTH, RIB_WIDTH), RIB_DEPTH)
s3d.cut(part, s3d.at(recess, on=s3d.grid(8, 5, RIB_SPACING, RIB_SPACING), z=BLOCK_HEIGHT - RIB_DEPTH))