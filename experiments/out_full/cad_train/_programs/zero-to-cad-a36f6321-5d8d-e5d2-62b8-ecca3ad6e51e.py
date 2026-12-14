import sand3d as s3d

WIDTH = 80.0
HEIGHT = 60.0
PLATE_THICKNESS = 5.0
RIB_HEIGHT = 2.0
RIB_WIDTH = 4.0
RIB_SPACING = 6.0
CHAMFER_SIZE = 0.3
HOLE_DIA = 5.0
HOLE_OFFSET = 10.0

plate = s3d.at(s3d.extrude("plate", s3d.rect(WIDTH, HEIGHT, chamfer=CHAMFER_SIZE), PLATE_THICKNESS), z=RIB_HEIGHT)
ribs = s3d.at(s3d.box("back_rib", RIB_WIDTH, HEIGHT, RIB_HEIGHT), on=s3d.grid(6, 1, RIB_WIDTH + RIB_SPACING).move(x=-7.0))
s3d.join(plate, ribs)
s3d.hole(plate, HOLE_DIA, on=s3d.grid(2, 2, 2 * HOLE_OFFSET, 2 * HOLE_OFFSET).move(z=RIB_HEIGHT))