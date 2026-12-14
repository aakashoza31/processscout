import sand3d as s3d

WIDTH = 70.0
DEPTH = 50.0
THICKNESS = 6.0
WALL_THICKNESS = 2.0
HINGE_WIDTH = 10.0
HINGE_THICKNESS = 1.0
NUB_LENGTH = 12.0
NUB_WIDTH = 8.0
NUB_HEIGHT = 4.0
VENT_SLIT_LENGTH = 30.0
VENT_SLIT_WIDTH = 1.0
CHAMFER = 0.1
FILLET = 0.3
HOLE_DIAMETER = 3.0
HOLE_SPACING = 30.0
HOLE_OFFSET = 10.0

part = s3d.at(s3d.box("Part", WIDTH, DEPTH, THICKNESS), x=-NUB_LENGTH / 2)
hinge = s3d.at(s3d.box("hinge recess", HINGE_WIDTH, DEPTH, THICKNESS - HINGE_THICKNESS), x=-WIDTH / 2 + HINGE_WIDTH / 2 - NUB_LENGTH / 2, z=HINGE_THICKNESS)
s3d.cut(part, hinge)
vent = s3d.at(s3d.box("vent cutter", VENT_SLIT_LENGTH, VENT_SLIT_WIDTH, THICKNESS), x=-NUB_LENGTH / 2, z=THICKNESS / 2)
s3d.cut(part, vent)
nub = s3d.at(s3d.box("nub", NUB_LENGTH, NUB_WIDTH, NUB_HEIGHT), x=WIDTH / 2)
s3d.join(part, nub)
hole_tool = s3d.at(s3d.cylinder("hole cutter", HOLE_DIAMETER, DEPTH + THICKNESS), x=-WIDTH / 2 + HOLE_OFFSET - NUB_LENGTH / 2, y=DEPTH / 2 + THICKNESS / 2, z=THICKNESS / 2, rx=90)
s3d.cut(part, hole_tool)
s3d.fillet(part, FILLET, edges="side")
s3d.chamfer(part, CHAMFER, edges="all")