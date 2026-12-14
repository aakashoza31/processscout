import sand3d as s3d
JAW_LENGTH = 70.0
JAW_WIDTH = 30.0
JAW_THICKNESS = 8.0
WALL_THICKNESS = 2.0
RIB_WIDTH = 3.0
RIB_HEIGHT = JAW_THICKNESS
RIB_DEPTH = 2.0
RIB_SPACING = 5.0
LATCH_THICKNESS = 1.5
LATCH_HEIGHT = 12.0
LATCH_WIDTH = 6.0
CHAMFER_SIZE = 0.5

rib_count = 5
rib_pitch = RIB_WIDTH + RIB_SPACING
rib_x = -(JAW_LENGTH / 2 - WALL_THICKNESS - RIB_WIDTH / 2) + (rib_count - 1) * rib_pitch / 2
ribs = s3d.at(s3d.box("ribs", RIB_WIDTH, RIB_DEPTH, RIB_HEIGHT), x=rib_x, y=JAW_WIDTH / 2 + RIB_DEPTH / 2, on=s3d.grid(rib_count, 1, rib_pitch))
jaw = s3d.box("jaw", JAW_LENGTH, JAW_WIDTH, JAW_THICKNESS)
s3d.join(jaw, ribs)
s3d.chamfer(jaw, CHAMFER_SIZE)
cut_width = JAW_THICKNESS - LATCH_THICKNESS
slot_y = -JAW_WIDTH / 2 + WALL_THICKNESS + LATCH_HEIGHT / 2
slot = s3d.at(s3d.box("latch cutter", LATCH_WIDTH + CHAMFER_SIZE * 4, cut_width, LATCH_HEIGHT), x=JAW_LENGTH / 2 - LATCH_WIDTH / 2 + CHAMFER_SIZE, y=slot_y, z=- (LATCH_HEIGHT - JAW_THICKNESS) / 2)
s3d.cut(jaw, slot)