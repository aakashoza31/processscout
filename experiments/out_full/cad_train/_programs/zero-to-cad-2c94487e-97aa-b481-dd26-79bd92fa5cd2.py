import sand3d as s3d

COVER_LENGTH = 80
COVER_WIDTH = 50
COVER_THICKNESS = 8
RIB_HEIGHT = 2
RIB_WIDTH = 6
RIB_SPACING = 10
RIB_MARGIN = 8
MOUNT_HOLE_DIAMETER = 5
EDGE_CHAMFER = 1

rib_pitch = RIB_WIDTH + RIB_SPACING
rib_count = int((COVER_LENGTH - 2 * RIB_MARGIN) / rib_pitch)
rib_length = COVER_WIDTH - 2 * RIB_MARGIN
rib_offset = -COVER_LENGTH / 2 + RIB_MARGIN + RIB_WIDTH / 2 + rib_pitch * (rib_count - 1) / 2

cover = s3d.extrude("Cover", s3d.rect(COVER_LENGTH, COVER_WIDTH), COVER_THICKNESS)
ribs = s3d.at(s3d.extrude("Ribs", s3d.rect(RIB_WIDTH, rib_length), RIB_HEIGHT), on=s3d.grid(rib_count, 1, rib_pitch).move(x=rib_offset), z=COVER_THICKNESS)
cover = s3d.join(cover, ribs)
hole_frame = s3d.Frame((0, -COVER_WIDTH / 2, COVER_THICKNESS / 2), normal=(0, -1, 0))
s3d.hole(cover, MOUNT_HOLE_DIAMETER, on=hole_frame)
s3d.chamfer(cover, EDGE_CHAMFER, edges="side")