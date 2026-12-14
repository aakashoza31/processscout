import sand3d as s3d

WIDTH = 80.0
DEPTH = 80.0
THICKNESS = 10.0
CENTRAL_APERTURE_DIAMETER = 30.0
HOLE_SPACING = 30.0
HOLE_DIAMETER = 6.0
OUTER_FILLET = 2.0
HOLE_CHAMFER = 0.5

plate = s3d.extrude("plate", s3d.rect(WIDTH, DEPTH, r=OUTER_FILLET), THICKNESS - HOLE_CHAMFER)
top = s3d.at(s3d.extrude("top_bevel", s3d.rect(WIDTH - 2 * HOLE_CHAMFER, DEPTH - 2 * HOLE_CHAMFER, r=OUTER_FILLET - HOLE_CHAMFER), HOLE_CHAMFER), z=THICKNESS - HOLE_CHAMFER)
s3d.join(plate, top)
s3d.hole(plate, CENTRAL_APERTURE_DIAMETER, on=(0, 0))
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(2, 2, HOLE_SPACING, HOLE_SPACING))
s3d.chamfer(plate, HOLE_CHAMFER, edges="top")