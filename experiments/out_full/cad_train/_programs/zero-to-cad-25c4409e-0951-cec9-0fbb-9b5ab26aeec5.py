import sand3d as s3d
import math

BLOCK_LENGTH = 80.0
BLOCK_WIDTH = 50.0
BLOCK_HEIGHT = 20.0
WALL_THICKNESS = 4.0
TAB_WIDTH = 20.0
TAB_HEIGHT = 10.0
TAB_DEPTH = 6.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_SPACING = 30.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = 4.0
RIB_COUNT = 2
LATCH_SLOT_WIDTH = 12.0
LATCH_SLOT_HEIGHT = 8.0
LATCH_SLOT_DEPTH = 4.0
LATCH_TAPER_ANGLE = 5.0

slot_taper_offset = LATCH_SLOT_DEPTH * math.tan(math.radians(LATCH_TAPER_ANGLE))
result = s3d.box("Part", BLOCK_LENGTH, BLOCK_WIDTH, BLOCK_HEIGHT)
inner = s3d.at(s3d.box("Cavity", BLOCK_LENGTH - 2 * WALL_THICKNESS, BLOCK_WIDTH - 2 * WALL_THICKNESS, BLOCK_HEIGHT - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(result, inner)
tab_cutter = s3d.at(s3d.box("Tab cutter", TAB_WIDTH, TAB_DEPTH, TAB_HEIGHT), y=-BLOCK_WIDTH / 2 + TAB_DEPTH / 2, z=BLOCK_HEIGHT / 2 - TAB_HEIGHT / 2)
s3d.cut(result, tab_cutter)
slot = s3d.extrude("Latch slot", s3d.rect(LATCH_SLOT_WIDTH - 2 * slot_taper_offset, LATCH_SLOT_HEIGHT - 2 * slot_taper_offset), LATCH_SLOT_DEPTH, taper=-LATCH_TAPER_ANGLE)
s3d.cut(result, s3d.at(slot, z=BLOCK_HEIGHT - LATCH_SLOT_DEPTH))
s3d.hole(result, MOUNT_HOLE_DIAMETER, on=s3d.grid(1, 2, 0, MOUNT_HOLE_SPACING).turn(ry=90).move(z=BLOCK_HEIGHT / 2), depth=BLOCK_LENGTH + 2 * WALL_THICKNESS)
ribs = s3d.at(s3d.box("Rib", RIB_THICKNESS, BLOCK_WIDTH - 2 * WALL_THICKNESS, RIB_HEIGHT), on=s3d.grid(RIB_COUNT, 1, (BLOCK_LENGTH - 2 * WALL_THICKNESS) / (RIB_COUNT + 1)).move(z=WALL_THICKNESS))
s3d.join(result, ribs)