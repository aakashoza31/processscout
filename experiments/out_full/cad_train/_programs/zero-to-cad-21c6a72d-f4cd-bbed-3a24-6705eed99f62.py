import sand3d as s3d
OUTER_DIAMETER = 80.0
WALL_THICKNESS = 5.0
LENGTH = 100.0
FLANGE_THICKNESS = 10.0
FLANGE_WIDTH = 20.0
GASKET_GROOVE_WIDTH = 5.0
GASKET_GROOVE_DEPTH = 2.0
CHAMFER_DISTANCE = 1.0
BOLT_HOLE_DIAMETER = 5.0
BOLT_HOLE_SPACING = 30.0
BOLT_HOLE_ROWS = 2
BOLT_HOLE_EDGE = 5.0
outer_radius = OUTER_DIAMETER / 2
inner_radius = outer_radius - WALL_THICKNESS
flange_radius = outer_radius + FLANGE_THICKNESS
wall = s3d.tube("conduit", OUTER_DIAMETER, inner_radius*2, LENGTH-FLANGE_WIDTH)
flange = s3d.at(s3d.tube("flange", flange_radius*2, inner_radius*2, FLANGE_WIDTH), z=LENGTH-FLANGE_WIDTH)
s3d.join(wall, flange)
s3d.split(wall, s3d.Frame((0,0,0), normal=(1,0,0)), keep="above")
s3d.at(wall, x=-flange_radius/2)