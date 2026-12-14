import sand3d as s3d

WIDTH = 80.0
DEPTH = 10.0
HEIGHT = 6.0
SLOT_WIDTH = 6.0
SLOT_HEIGHT = 4.0
FILLET_RADIUS = 1.5
CHAMFER = 0.5
HOLE_POSITION_1 = 25.0
HOLE_POSITION_2 = 55.0
HOLE_DIAMETER = 3.0
CBORE_DIAMETER = 5.5
CBORE_DEPTH = 3.5

base = s3d.extrude("parametric_base", s3d.rect(WIDTH, DEPTH, r=FILLET_RADIUS), HEIGHT, taper=0)
s3d.chamfer(base, CHAMFER, edges="top")
slot_tool = s3d.at(s3d.box("slot", DEPTH + CHAMFER, SLOT_WIDTH, SLOT_HEIGHT), x=WIDTH / 2 - DEPTH / 2, z=HEIGHT / 2 - SLOT_HEIGHT / 2)
s3d.cut(base, slot_tool)
s3d.hole(base, HOLE_DIAMETER, on=[s3d.Frame((HOLE_POSITION_1 - WIDTH / 2, 0, 0)), s3d.Frame((HOLE_POSITION_2 - WIDTH / 2, 0, 0))], cbore=(CBORE_DIAMETER, CBORE_DEPTH))