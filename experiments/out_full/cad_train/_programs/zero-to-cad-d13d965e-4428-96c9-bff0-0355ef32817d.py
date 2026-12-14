import sand3d as s3d
import math

COVER_WIDTH = 80.0
COVER_HEIGHT = 50.0
COVER_THICKNESS = 8.0
WAVE_AMPLITUDE = 3.0
WAVE_COUNT = 6
SLOT_WIDTH = 4.0
SLOT_HEIGHT = 10.0
SLOT_SPACING_X = 10.0
SLOT_SPACING_Y = 12.0
SLOT_ROWS = 3
SLOT_COLS = 5
CHAMFER_SIZE = 1.0
MOUNT_HOLE_DIA = 5.0
MOUNT_HOLE_SPACING_X = 60.0
MOUNT_HOLE_SPACING_Y = 30.0

# The upper edge follows the sampled six-step sine wave, from right to left.
cover = s3d.extrude("Cover", s3d.poly([
    (-COVER_WIDTH / 2, -COVER_HEIGHT / 2),
    (COVER_WIDTH / 2, -COVER_HEIGHT / 2),
    (COVER_WIDTH / 2, COVER_HEIGHT / 2),
    (COVER_WIDTH / 6, COVER_HEIGHT / 2 + WAVE_AMPLITUDE * math.sin(4 * math.pi / 3)),
    (COVER_WIDTH / 3, COVER_HEIGHT / 2 + WAVE_AMPLITUDE * math.sin(5 * math.pi / 3)),
    (0, COVER_HEIGHT / 2),
    (-COVER_WIDTH / 6, COVER_HEIGHT / 2 + WAVE_AMPLITUDE * math.sin(2 * math.pi / 3)),
    (-COVER_WIDTH / 3, COVER_HEIGHT / 2 + WAVE_AMPLITUDE * math.sin(math.pi / 3)),
    (-COVER_WIDTH / 2, COVER_HEIGHT / 2),
]), COVER_THICKNESS)
s3d.chamfer(cover, CHAMFER_SIZE)
slot_cut_depth = SLOT_HEIGHT + CHAMFER_SIZE * 2
slot_center_y = COVER_HEIGHT / 2 + WAVE_AMPLITUDE / 2 - slot_cut_depth / 2
slot_tools = s3d.at(s3d.box("Vent slots", SLOT_WIDTH, slot_cut_depth, COVER_THICKNESS + CHAMFER_SIZE * 2), on=s3d.grid(SLOT_COLS, 1, SLOT_SPACING_X), y=slot_center_y, z=COVER_THICKNESS / 2)
s3d.cut(cover, slot_tools)