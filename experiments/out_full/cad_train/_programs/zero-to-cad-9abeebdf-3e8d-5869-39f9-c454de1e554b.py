import sand3d as s3d

OVERALL_WIDTH = 80.0
OVERALL_HEIGHT = 120.0
PLATE_THICKNESS = 4.0
CUTOUT_WIDTH = 40.0
CUTOUT_HEIGHT = 60.0
RIB_DEPTH = 6.0
RIB_HEIGHT = OVERALL_HEIGHT - 20.0
RIB_WIDTH = OVERALL_WIDTH - 20.0
FILLET_RADIUS = 1.0
CHAMFER_DISTANCE = 0.5
CUTTER_DEPTH = PLATE_THICKNESS + 2.0
RIB_CENTER_Y = OVERALL_HEIGHT / 2 + RIB_DEPTH / 2
RIB_CENTER_X = OVERALL_WIDTH / 2 + RIB_DEPTH / 2

plate = s3d.box("BasePlate", OVERALL_WIDTH, OVERALL_HEIGHT, PLATE_THICKNESS)
s3d.hole(plate, CUTOUT_WIDTH, depth=PLATE_THICKNESS)
# Replace the circular hole with the source's rectangular through-opening.
s3d.cut(plate, s3d.at(s3d.box("Cutout", CUTOUT_WIDTH, CUTOUT_HEIGHT, CUTTER_DEPTH), z=-1))
y_ribs = s3d.at(s3d.box("Y_Ribs", RIB_WIDTH, RIB_DEPTH, PLATE_THICKNESS), on=s3d.grid(1, 2, 0, OVERALL_HEIGHT + RIB_DEPTH))
x_ribs = s3d.at(s3d.box("X_Ribs", RIB_DEPTH, RIB_HEIGHT, PLATE_THICKNESS), on=s3d.grid(2, 1, OVERALL_WIDTH + RIB_DEPTH, 0))
s3d.join(plate, y_ribs, x_ribs)
s3d.fillet(plate, FILLET_RADIUS, edges="all")
s3d.chamfer(plate, CHAMFER_DISTANCE, edges="all", angle=30)
