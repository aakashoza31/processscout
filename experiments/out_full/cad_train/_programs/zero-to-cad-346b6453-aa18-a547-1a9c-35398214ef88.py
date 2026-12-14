import sand3d as s3d
import math
COVER_WIDTH = 80.0
COVER_HEIGHT = 50.0
COVER_THICKNESS = 5.0
BORDER_FILLET = 2.0
HEX_SIDE = 5.0
HEX_DEPTH = COVER_THICKNESS
MARGIN = 4.0
MOUNT_HOLE_DIA = 5.0
MOUNT_OFFSET = 10.0
RIB_WIDTH = 2.0
RIB_HEIGHT = 2.0
RIB_SPACING = 12.0
cover = s3d.extrude("Cover", s3d.rect(COVER_WIDTH, COVER_HEIGHT, r=BORDER_FILLET), COVER_THICKNESS)
hex_rows = [s3d.grid(4, 1, HEX_SIDE * 3).move(x=-13.5, y=-21.0), s3d.grid(4, 1, HEX_SIDE * 3).move(x=-6.0, y=-21.0 + math.sqrt(3) * HEX_SIDE), s3d.grid(4, 1, HEX_SIDE * 3).move(x=-13.5, y=-21.0 + 2 * math.sqrt(3) * HEX_SIDE), s3d.grid(4, 1, HEX_SIDE * 3).move(x=-6.0, y=-21.0 + 3 * math.sqrt(3) * HEX_SIDE)]
hex_frames = hex_rows[0] + hex_rows[1] + hex_rows[2] + hex_rows[3]
s3d.pocket(cover, s3d.polygon(6, HEX_SIDE), depth=HEX_DEPTH, on=hex_frames)
mount_frames = [s3d.Frame((-COVER_WIDTH / 2 + MOUNT_OFFSET, -COVER_HEIGHT / 2 + MOUNT_OFFSET, 0)), s3d.Frame((COVER_WIDTH / 2 - MOUNT_OFFSET, -COVER_HEIGHT / 2 + MOUNT_OFFSET, 0)), s3d.Frame((COVER_WIDTH / 2 - MOUNT_OFFSET, COVER_HEIGHT / 2 - MOUNT_OFFSET, 0)), s3d.Frame((-COVER_WIDTH / 2 + MOUNT_OFFSET, COVER_HEIGHT / 2 - MOUNT_OFFSET, 0))]
s3d.hole(cover, MOUNT_HOLE_DIA, on=mount_frames)
rib_count = int((COVER_WIDTH - 2 * MARGIN) / RIB_SPACING) + 1
rib = s3d.box("Rib", RIB_WIDTH, COVER_HEIGHT - 2 * MARGIN, RIB_HEIGHT)
ribs = s3d.at(rib, on=s3d.grid(rib_count, 1, RIB_SPACING).move(x=0, z=-RIB_HEIGHT))
s3d.join(cover, ribs)