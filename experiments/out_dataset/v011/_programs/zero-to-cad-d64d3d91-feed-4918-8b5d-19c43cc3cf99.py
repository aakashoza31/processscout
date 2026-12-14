import sand3d as s3d

OVERALL_WIDTH = 60.0
OVERALL_DEPTH = 30.0
SPACER_THICKNESS = 8.0
HOLE_DIAMETER = 8.0
TOP_FILLET_RADIUS = 3.0
CHAMFER_DISTANCE = 1.0
NOTCH_WIDTH = 20.0
NOTCH_HEIGHT = 6.0
NOTCH_DEPTH = 4.0
RIB_WIDTH = 4.0
RIB_HEIGHT = 6.0
RIB_THICKNESS = 3.0
RIB_COUNT = 3
TOP_PLATE_EXTRA = 10.0
TOP_PLATE_THICKNESS = 4.0

plate_width = OVERALL_WIDTH + TOP_PLATE_EXTRA
plate_depth = OVERALL_DEPTH + TOP_PLATE_EXTRA
rib_y = -OVERALL_DEPTH / 2 + RIB_HEIGHT / 2 + 5
rib_z_top = SPACER_THICKNESS + RIB_THICKNESS
cutter_extra = 2.0
base = s3d.extrude("SpacerAssembly", s3d.rect(OVERALL_WIDTH, OVERALL_DEPTH, chamfer=CHAMFER_DISTANCE), SPACER_THICKNESS)
s3d.hole(base, HOLE_DIAMETER)
notch_tool = s3d.at(s3d.box("Notch", NOTCH_WIDTH, NOTCH_DEPTH + cutter_extra, NOTCH_HEIGHT), y=OVERALL_DEPTH / 2 - NOTCH_DEPTH / 2 + cutter_extra / 2, z=SPACER_THICKNESS / 2 - NOTCH_HEIGHT / 2)
s3d.cut(base, notch_tool)
ribs = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_HEIGHT, RIB_THICKNESS), on=s3d.grid(RIB_COUNT, 1, OVERALL_WIDTH / 2 - RIB_WIDTH / 2 - 5), y=rib_y, z=SPACER_THICKNESS)
s3d.join(base, ribs)
plate = s3d.at(s3d.extrude("TopPlate", s3d.rect(plate_width, plate_depth, r=TOP_FILLET_RADIUS), TOP_PLATE_THICKNESS), z=rib_z_top)
s3d.join(base, plate)