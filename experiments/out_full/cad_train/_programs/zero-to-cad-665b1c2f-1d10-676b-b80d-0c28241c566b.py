import sand3d as s3d

PANEL_LENGTH = 80
PANEL_WIDTH = 50
PLATE_THICKNESS = 4
WALL_THICKNESS = 1
HOLE_DIAMETER = 6
HOLE_SPACING = 12
CHAMFER_SIZE = 0.5
RIB_WIDTH = 10
RIB_HEIGHT = 8
RIB_OFFSET = 5
SLOT_LENGTH = PANEL_LENGTH * 0.5
SLOT_WIDTH = WALL_THICKNESS * 2
NUM_HOLES = 6

panel = s3d.extrude("Panel", s3d.rect(PANEL_LENGTH, PANEL_WIDTH, chamfer=CHAMFER_SIZE), PLATE_THICKNESS)
rib_center_x = -PANEL_LENGTH / 2 + RIB_OFFSET + RIB_WIDTH / 2
rib = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_HEIGHT, PLATE_THICKNESS), x=rib_center_x)
s3d.join(panel, rib)
slot = s3d.box("Central slot cutter", SLOT_LENGTH, SLOT_WIDTH, PLATE_THICKNESS * 2)
s3d.cut(panel, slot)
hole_start_x = -PANEL_LENGTH / 2 + 2 * WALL_THICKNESS + HOLE_DIAMETER / 2
hole_frames = s3d.grid(NUM_HOLES, 1, HOLE_SPACING).move(x=hole_start_x + (NUM_HOLES - 1) * HOLE_SPACING / 2)
s3d.hole(panel, HOLE_DIAMETER, on=hole_frames)