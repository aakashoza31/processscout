import sand3d as s3d

BLOCK_LENGTH = 80.0
BLOCK_WIDTH = 40.0
BLOCK_HEIGHT = 15.0
SLOT_LENGTH = 30.0
SLOT_WIDTH = 10.0
SLOT_DEPTH = 5.0
RIB_THICKNESS = 4.0
RIB_MARGIN = 5.0
RIB_COUNT = 4
HOLE_DIAMETER = 6.0
HOLE_PITCH = 30.0
CHAMFER_DISTANCE = 1.0

base = s3d.extrude("base", s3d.rect(BLOCK_LENGTH, BLOCK_WIDTH, chamfer=CHAMFER_DISTANCE), BLOCK_HEIGHT)
s3d.pocket(base, s3d.rect(SLOT_LENGTH, SLOT_WIDTH), depth=SLOT_DEPTH, on=base.face("top"))
rib_length = BLOCK_LENGTH - 2 * RIB_MARGIN
rib_spacing = rib_length / (RIB_COUNT - 1)
rib = s3d.box("rib", RIB_THICKNESS, rib_length, BLOCK_HEIGHT)
rib_frames = s3d.grid(RIB_COUNT, 1, rib_spacing)
right_ribs = s3d.at(s3d.copy(rib), on=rib_frames.move(y=BLOCK_WIDTH / 2 + rib_length / 2))
left_ribs = s3d.at(rib, on=rib_frames.move(y=-(BLOCK_WIDTH / 2 + rib_length / 2)))
s3d.join(base, right_ribs, left_ribs)
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(2, 1, HOLE_PITCH))