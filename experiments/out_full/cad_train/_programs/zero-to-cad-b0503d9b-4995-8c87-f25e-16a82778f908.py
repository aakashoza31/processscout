import sand3d as s3d

WIDTH = 80.0
DEPTH = 40.0
PLATE_THICKNESS = 8.0
GUSSET_WIDTH = 30.0
GUSSET_DEPTH = 20.0
GUSSET_HEIGHT = 6.0
POCKET_RADIUS = 5.0
CHAMFER = 0.8
HOLE_DIAMETER = 4.0
HOLE_DEPTH = 5.0
HOLE_SPACING = 25.0
HOLE_OFFSET_Y = 0.0

plate = s3d.extrude("plate", s3d.rect(WIDTH, DEPTH), PLATE_THICKNESS)
s3d.hole(plate, POCKET_RADIUS * 2)
gusset = s3d.extrude("gusset", s3d.poly([(-GUSSET_WIDTH / 2, -GUSSET_DEPTH / 2), (GUSSET_WIDTH / 2, -GUSSET_DEPTH / 2), (0, GUSSET_DEPTH / 2)]), GUSSET_HEIGHT)
gusset = s3d.at(gusset, z=PLATE_THICKNESS)
s3d.join(plate, gusset)
s3d.hole(plate, HOLE_DIAMETER, depth=HOLE_DEPTH, on=s3d.ring(1, 0).move(y=HOLE_OFFSET_Y).move(z=PLATE_THICKNESS + GUSSET_HEIGHT - HOLE_DEPTH))
s3d.hole(plate, HOLE_DIAMETER, depth=HOLE_DEPTH, on=s3d.grid(2, 1, 2 * HOLE_SPACING).move(y=HOLE_OFFSET_Y).move(z=PLATE_THICKNESS + GUSSET_HEIGHT - HOLE_DEPTH))
s3d.chamfer(plate, CHAMFER)