import sand3d as s3d

OUTER_WIDTH = 80.0
OUTER_HEIGHT = 60.0
FRAME_HEIGHT = 20.0
WALL_THICKNESS = 4.0
HOLE_DIA = 6.5
HOLE_OFFSET = 10.0
CUTOUT_WIDTH = 20.0
CUTOUT_HEIGHT = 12.0
CHAMFER_DISTANCE = 0.8
SLOT_WIDTH = 5.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 3.0

slot_length = OUTER_WIDTH - 2 * HOLE_OFFSET
lcx = -OUTER_WIDTH / 2 + CUTOUT_WIDTH / 2 + 5
rcx = OUTER_WIDTH / 2 - CUTOUT_WIDTH / 2 - 5
cutter_depth = FRAME_HEIGHT + 2 * WALL_THICKNESS
rib_overlap = CHAMFER_DISTANCE / 10
rib_bottom = FRAME_HEIGHT - rib_overlap

frame = s3d.extrude("frame", s3d.rect(OUTER_WIDTH, OUTER_HEIGHT), FRAME_HEIGHT)
s3d.cut(frame,
    s3d.at(s3d.extrude("left_cutout", s3d.rect(CUTOUT_WIDTH, CUTOUT_HEIGHT), cutter_depth), x=lcx, z=-WALL_THICKNESS),
    s3d.at(s3d.extrude("right_cutout", s3d.rect(CUTOUT_WIDTH, CUTOUT_HEIGHT), cutter_depth), x=rcx, z=-WALL_THICKNESS),
    s3d.at(s3d.extrude("slot", s3d.rect(slot_length, SLOT_WIDTH), cutter_depth), z=-WALL_THICKNESS))
s3d.hole(frame, HOLE_DIA, on=s3d.grid(2, 2, OUTER_WIDTH - 2 * HOLE_OFFSET, OUTER_HEIGHT - 2 * HOLE_OFFSET))
rib = s3d.at(s3d.extrude("rib", s3d.rect(slot_length, RIB_WIDTH), RIB_HEIGHT + rib_overlap), z=rib_bottom)
s3d.join(frame, rib)
s3d.chamfer(frame, CHAMFER_DISTANCE, angle=45)
