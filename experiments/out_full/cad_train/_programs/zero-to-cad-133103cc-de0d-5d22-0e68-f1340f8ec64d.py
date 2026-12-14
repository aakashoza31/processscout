import sand3d as s3d

PLATE_WIDTH = 100.0
PLATE_HEIGHT = 80.0
PLATE_THICKNESS = 5.0
RIB_BASE_WIDTH = 10.0
RIB_HEIGHT = 8.0
RIB_SPACING = 20.0
RIB_OFFSET_X = 5.0
CUTOUT_WIDTH = 40.0
CUTOUT_HEIGHT = 20.0
CUTOUT_OFFSET_X = 0.0
CUTOUT_OFFSET_Y = -10.0
CHAMFER_DIST = 1.0
HOLE_DIAMETER = 5.0
HOLE_OFFSET = 10.0

plate = s3d.box("BasePlate", PLATE_WIDTH, PLATE_HEIGHT, PLATE_THICKNESS)
rib_profile = s3d.poly([(-RIB_BASE_WIDTH / 2, 0), (RIB_BASE_WIDTH / 2, 0), (0, RIB_BASE_WIDTH / 2)])
rib = s3d.extrude("Rib", rib_profile, RIB_HEIGHT)
ribs = s3d.at(rib, on=s3d.grid(5, 1, RIB_SPACING).move(z=PLATE_THICKNESS))
s3d.join(plate, ribs)
s3d.pocket(plate, s3d.rect(CUTOUT_WIDTH, CUTOUT_HEIGHT), depth=2 * (PLATE_THICKNESS + RIB_HEIGHT), on=plate.face("top").move(x=CUTOUT_OFFSET_X, y=CUTOUT_OFFSET_Y))
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(2, 2, PLATE_WIDTH - 2 * HOLE_OFFSET, PLATE_HEIGHT - 2 * HOLE_OFFSET))
s3d.chamfer(plate, CHAMFER_DIST, edges="side")