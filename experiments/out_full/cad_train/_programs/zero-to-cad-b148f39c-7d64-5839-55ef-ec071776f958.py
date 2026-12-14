import sand3d as s3d
import math

BLOCK_LENGTH = 80.0
BLOCK_WIDTH = 50.0
BLOCK_HEIGHT = 20.0
WALL_THICKNESS = 4.0
FLANK_WIDTH = 15.0
FLANK_ANGLE = 20.0
CABLE_HOLE_DIA = 4.0
CABLE_HOLE_SPACING = 12.0
CABLE_HOLE_ROWS = 2
CABLE_HOLE_COLS = 3
MOUNT_HOLE_DIA = 5.0
MOUNT_HOLE_SPACING = 30.0
RIB_HEIGHT = 6.0
RIB_THICKNESS = 3.0
CHAMFER_SIZE = 0.8

flank_offset = FLANK_WIDTH * math.tan(math.radians(FLANK_ANGLE))
inner_flank_offset = (FLANK_WIDTH - WALL_THICKNESS) * math.tan(math.radians(FLANK_ANGLE))
center_x = (BLOCK_LENGTH + flank_offset) / 2
center_y = BLOCK_WIDTH / 2
outer_profile = s3d.poly([
    (-center_x, -center_y),
    (BLOCK_LENGTH - center_x, -center_y),
    (BLOCK_LENGTH - center_x, BLOCK_WIDTH - FLANK_WIDTH - center_y),
    (BLOCK_LENGTH + flank_offset - center_x, center_y),
    (-center_x, center_y),
])
inner_profile = s3d.poly([
    (WALL_THICKNESS - center_x, WALL_THICKNESS - center_y),
    (BLOCK_LENGTH - WALL_THICKNESS - center_x, WALL_THICKNESS - center_y),
    (BLOCK_LENGTH - WALL_THICKNESS - center_x, BLOCK_WIDTH - FLANK_WIDTH - WALL_THICKNESS - center_y),
    (BLOCK_LENGTH + inner_flank_offset - WALL_THICKNESS - center_x, BLOCK_WIDTH - WALL_THICKNESS - center_y),
    (WALL_THICKNESS - center_x, BLOCK_WIDTH - WALL_THICKNESS - center_y),
])
outer = s3d.extrude("outer shell", outer_profile, BLOCK_HEIGHT)
cavity = s3d.extrude("closed cavity", inner_profile, BLOCK_HEIGHT - 2 * WALL_THICKNESS, on=s3d.Frame((0, 0, WALL_THICKNESS)))
s3d.cut(outer, cavity)

cable_frame = s3d.Frame((0, BLOCK_WIDTH - center_y, BLOCK_HEIGHT / 2), normal=(0, 1, 0), up=(0, 0, 1))
s3d.hole(outer, CABLE_HOLE_DIA, depth=2 * WALL_THICKNESS, on=s3d.grid(CABLE_HOLE_COLS, CABLE_HOLE_ROWS, CABLE_HOLE_SPACING, CABLE_HOLE_SPACING, on=cable_frame))
s3d.hole(outer, MOUNT_HOLE_DIA, depth=2 * WALL_THICKNESS, on=s3d.grid(2, 2, MOUNT_HOLE_SPACING, MOUNT_HOLE_SPACING).move(z=BLOCK_HEIGHT))

rib = s3d.box("internal rib", RIB_THICKNESS, RIB_THICKNESS, RIB_HEIGHT)
ribs = s3d.at(rib, on=[
    s3d.Frame((-center_x + WALL_THICKNESS + RIB_THICKNESS / 2, -center_y + WALL_THICKNESS + RIB_THICKNESS / 2, 0)),
    s3d.Frame((BLOCK_LENGTH - center_x - WALL_THICKNESS - RIB_THICKNESS / 2, -center_y + WALL_THICKNESS + RIB_THICKNESS / 2, 0)),
    s3d.Frame((-center_x + WALL_THICKNESS + RIB_THICKNESS / 2, center_y - WALL_THICKNESS - RIB_THICKNESS / 2, 0)),
    s3d.Frame((BLOCK_LENGTH - center_x - WALL_THICKNESS - RIB_THICKNESS / 2, center_y - WALL_THICKNESS - RIB_THICKNESS / 2, 0)),
])
s3d.join(outer, ribs)
s3d.chamfer(outer, CHAMFER_SIZE, edges="side", angle=89.0)