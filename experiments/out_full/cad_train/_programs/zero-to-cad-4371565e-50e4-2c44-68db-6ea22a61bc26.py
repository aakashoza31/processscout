import sand3d as s3d
OUTER_DIAMETER = 40.0
WALL_THICKNESS = 4.0
LENGTH = 60.0
FLANGE_THICKNESS = 5.0
FLANGE_OVERHANG = 2.0
LATCH_WIDTH = 8.0
LATCH_HEIGHT = 6.0
LATCH_DEPTH = 3.0
INTERIOR_FILLET = 1.0
OUTER_CHAMFER = 1.0
inner_diameter = OUTER_DIAMETER - 2 * WALL_THICKNESS
bore_depth = LENGTH - FLANGE_THICKNESS
outer_radius = OUTER_DIAMETER / 2
flange_radius = outer_radius + FLANGE_OVERHANG
latch_x = inner_diameter / 2 - LATCH_DEPTH / 2
latch_z = LENGTH - FLANGE_THICKNESS - LATCH_HEIGHT / 2
body = s3d.tube("socket", OUTER_DIAMETER, inner_diameter, bore_depth)
flange = s3d.at(s3d.cylinder("flange", 2 * flange_radius, FLANGE_THICKNESS), z=bore_depth)
s3d.join(body, flange)
latch = s3d.at(s3d.box("latch", LATCH_WIDTH, LATCH_HEIGHT, LATCH_DEPTH), x=latch_x, z=latch_z)
s3d.join(body, latch)
s3d.chamfer(body, OUTER_CHAMFER, edges="top")