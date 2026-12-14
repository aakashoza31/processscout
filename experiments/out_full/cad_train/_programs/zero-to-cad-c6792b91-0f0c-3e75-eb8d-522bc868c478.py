import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_HEIGHT = 50.0
PLATE_THICKNESS = 6.0
LUG_WIDTH = 20.0
LUG_HEIGHT = 30.0
LUG_THICKNESS = 6.0
LUG_OVERLAP = 5.0
SLOT_WIDTH = 30.0
SLOT_HEIGHT = 40.0
HOLE_DIAMETER = 4.0
HOLE_OFFSET_X = 20.0
HOLE_OFFSET_Y = 15.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = 15.0
RIB_SPACING = 12.0
CHAMFER_SIZE = 0.5

plate = s3d.extrude("plate", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT), PLATE_THICKNESS)
lug_center_x = PLATE_WIDTH / 2 + LUG_WIDTH / 2 - LUG_OVERLAP
left_lug = s3d.at(s3d.box("left lug", LUG_WIDTH, LUG_HEIGHT, LUG_THICKNESS), x=-lug_center_x)
right_lug = s3d.at(s3d.box("right lug", LUG_WIDTH, LUG_HEIGHT, LUG_THICKNESS), x=lug_center_x)
s3d.join(plate, left_lug, right_lug)
s3d.cut(plate, s3d.extrude("slot cutter", s3d.rect(SLOT_WIDTH, SLOT_HEIGHT), PLATE_THICKNESS + 2))
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(2, 2, PLATE_WIDTH - 2 * HOLE_OFFSET_X, PLATE_HEIGHT - 2 * HOLE_OFFSET_Y))
rib_nx = int((PLATE_WIDTH - 2 * HOLE_OFFSET_X) // RIB_SPACING) + 1
rib_ny = int((PLATE_HEIGHT - 2 * HOLE_OFFSET_Y) // RIB_SPACING) + 1
rib_tool = s3d.extrude("rib pocket", s3d.rect(RIB_THICKNESS, RIB_HEIGHT), RIB_THICKNESS)
rib_frames = s3d.grid(rib_nx, rib_ny, RIB_SPACING, RIB_SPACING).move(x=-PLATE_WIDTH / 2 + HOLE_OFFSET_X, y=-PLATE_HEIGHT / 2 + HOLE_OFFSET_Y, z=PLATE_THICKNESS - RIB_THICKNESS)
s3d.cut(plate, s3d.at(rib_tool, on=rib_frames))
s3d.chamfer(plate, CHAMFER_SIZE, angle=45)