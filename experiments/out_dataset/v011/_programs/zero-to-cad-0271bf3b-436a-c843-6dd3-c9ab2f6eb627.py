import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_HEIGHT = 60.0
PLATE_THICKNESS = 5.0
CHAMFER_SIZE = 2.0
HOLE_DIAMETER = 6.0
HOLE_SPACING = 20.0
HOLE_OFFSET_Y = -10.0
RIB_WIDTH = 10.0
RIB_DEPTH = 8.0
RIB_HEIGHT = 4.0
RIB_SPACING = 15.0
CABLE_SLOT_WIDTH = 12.0
CABLE_SLOT_HEIGHT = 6.0
CABLE_SLOT_OFFSET_Y = 20.0

rib_count = int((PLATE_WIDTH - 2 * RIB_SPACING) // RIB_SPACING) + 1
first_rib_x = -PLATE_WIDTH / 2 + RIB_SPACING
rib_grid_x = first_rib_x + (rib_count - 1) * RIB_SPACING / 2 - (rib_count - 1) * RIB_SPACING / 2
rib_grid_x = (first_rib_x + first_rib_x + (rib_count - 1) * RIB_SPACING) / 2

plate = s3d.extrude("BasePlate", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT, chamfer=CHAMFER_SIZE), PLATE_THICKNESS)
ribs = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_DEPTH, RIB_HEIGHT), on=s3d.grid(rib_count, 1, RIB_SPACING).move(x=rib_grid_x))
ribs = s3d.at(ribs, z=PLATE_THICKNESS)
s3d.join(plate, ribs)
s3d.pocket(plate, s3d.rect(CABLE_SLOT_WIDTH, CABLE_SLOT_HEIGHT), depth=PLATE_THICKNESS, on=s3d.bbox(plate, "+Z").move(y=CABLE_SLOT_OFFSET_Y))
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(3, 1, HOLE_SPACING).move(y=HOLE_OFFSET_Y))