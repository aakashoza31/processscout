import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_DEPTH = 20.0
PLATE_THICKNESS = 8.0
RIB_COUNT = 4
RIB_WIDTH = 4.0
RIB_HEIGHT = 6.0
HOLE_COUNT = 5
HOLE_SPACING = 12.0
HOLE_DIAMETER = 3.0
CBORE_DIAMETER = 5.0
CBORE_DEPTH = 2.0
HINGE_HOLE_DIAMETER = 4.0
CHAMFER = 0.5

plate = s3d.at(s3d.box("plate", PLATE_WIDTH, PLATE_DEPTH, PLATE_THICKNESS), x=-3)
s3d.chamfer(plate, CHAMFER)
rib_spacing = (PLATE_DEPTH - RIB_COUNT * RIB_WIDTH) / (RIB_COUNT + 1)
ribs = [s3d.at(s3d.box("rib", RIB_HEIGHT, RIB_WIDTH, PLATE_THICKNESS), x=PLATE_WIDTH / 2 + RIB_HEIGHT / 2 - 3, y=-PLATE_DEPTH / 2 + rib_spacing * (i + 1) + RIB_WIDTH * i + RIB_WIDTH / 2) for i in range(RIB_COUNT)]
s3d.join(plate, ribs)
hole_margin = (PLATE_WIDTH - (HOLE_COUNT - 1) * HOLE_SPACING) / 2
hole_frames = [s3d.Frame((hole_margin + i * HOLE_SPACING - 3, 0, 0)) for i in range(HOLE_COUNT)]
s3d.hole(plate, HOLE_DIAMETER, on=hole_frames, depth=PLATE_THICKNESS + RIB_HEIGHT + 2 * CHAMFER)
s3d.hole(plate, CBORE_DIAMETER, on=[frame.move(z=PLATE_THICKNESS / 2) for frame in hole_frames], depth=CBORE_DEPTH)
s3d.hole(plate, HINGE_HOLE_DIAMETER)
