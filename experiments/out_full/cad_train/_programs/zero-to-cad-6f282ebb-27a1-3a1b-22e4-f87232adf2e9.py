import sand3d as s3d

PLATE_LENGTH = 100.0
PLATE_WIDTH = 80.0
PLATE_THICKNESS = 5.0
OUTER_CHAMFER = 0.8
CENTRAL_CUTOUT_WIDTH = 40.0
CENTRAL_CUTOUT_HEIGHT = 30.0
HOLE_DIA = 6.0
HOLE_SPACING = 20.0
RIB_WIDTH = 10.0
RIB_HEIGHT = 2.0
RIB_SPACING = 15.0
RIB_COUNT = 3

plate = s3d.extrude("plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, chamfer=OUTER_CHAMFER), PLATE_THICKNESS)
s3d.pocket(plate, s3d.rect(CENTRAL_CUTOUT_WIDTH, CENTRAL_CUTOUT_HEIGHT), depth=PLATE_THICKNESS)
s3d.hole(plate, HOLE_DIA, on=s3d.grid(4, 1, HOLE_SPACING).move(x=-1.5 * HOLE_SPACING), depth=PLATE_THICKNESS)
rib_pitch = RIB_WIDTH + RIB_SPACING
rib_first_x = -PLATE_LENGTH / 2 + OUTER_CHAMFER + RIB_WIDTH / 2
rib_frames = s3d.grid(RIB_COUNT, 1, rib_pitch).move(x=rib_first_x + (RIB_COUNT - 1) * rib_pitch / 2)
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, PLATE_WIDTH - 2 * OUTER_CHAMFER, RIB_HEIGHT), on=rib_frames)
s3d.join(plate, ribs)