import sand3d as s3d

WIDTH = 80.0
DEPTH = 50.0
BASE_THICKNESS = 6.0
LIP_HEIGHT = 4.0
LIP_THICKNESS = 5.0
RIB_HEIGHT = 3.0
RIB_WIDTH = 60.0
RIB_DEPTH = 30.0
HOLE_SPACING = 40.0
HOLE_OFFSET_Y = 0.0
HOLE_DIAMETER = 3.5
CBORE_DIAMETER = 6.0
CBORE_DEPTH = 3.0
CHAMFER_AMOUNT = 0.8

base = s3d.at(s3d.box("Base", WIDTH, DEPTH, BASE_THICKNESS), z=RIB_HEIGHT)
rim = s3d.at(s3d.box("Rim", WIDTH, DEPTH, LIP_HEIGHT), z=RIB_HEIGHT + BASE_THICKNESS)
s3d.join(base, rim)
cavity = s3d.at(s3d.box("Cavity tool", WIDTH - 2 * LIP_THICKNESS, DEPTH - 2 * LIP_THICKNESS, LIP_HEIGHT), z=RIB_HEIGHT + BASE_THICKNESS)
s3d.cut(base, cavity)
rib = s3d.box("Rib", RIB_WIDTH, RIB_DEPTH, RIB_HEIGHT)
s3d.join(base, rib)
hole_frames = s3d.grid(2, 1, HOLE_SPACING).move(y=DEPTH / 2, z=RIB_HEIGHT + BASE_THICKNESS / 2 + LIP_HEIGHT / 2 + HOLE_OFFSET_Y).turn(rx=90)
s3d.hole(base, HOLE_DIAMETER, cbore=(CBORE_DIAMETER, CBORE_DEPTH), on=hole_frames)
s3d.chamfer(base, CHAMFER_AMOUNT, angle=30)