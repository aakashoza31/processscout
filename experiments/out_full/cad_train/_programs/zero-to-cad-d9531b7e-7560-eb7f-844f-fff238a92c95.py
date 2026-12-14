import sand3d as s3d
import math
OUTER_DIAMETER = 90.0
THICKNESS = 8.0
CHAMFER_DISTANCE = 0.5
MOUNT_HOLE_DIA = 5.0
MOUNT_HOLE_OFFSET = 30.0
BOSS_RADIUS = 12.0
BOSS_HEIGHT = 2.0
CELL_FLAT = 10.0
INNER_RADIUS = OUTER_DIAMETER / 2 - THICKNESS
HEX_SIDE = CELL_FLAT / math.sqrt(3)
HEX_WIDTH = 2 * HEX_SIDE
HEX_HEIGHT = CELL_FLAT
base = s3d.cylinder("Base", OUTER_DIAMETER, THICKNESS)
boss = s3d.at(s3d.cylinder("Boss", BOSS_RADIUS * 2, BOSS_HEIGHT), z=THICKNESS)
s3d.join(base, boss)
s3d.hole(base, MOUNT_HOLE_DIA, on=[(MOUNT_HOLE_OFFSET, 0), (-MOUNT_HOLE_OFFSET, 0), (0, MOUNT_HOLE_OFFSET), (0, -MOUNT_HOLE_OFFSET)])
s3d.chamfer(base, CHAMFER_DISTANCE)
hex_cutter = s3d.extrude("Hex cutter", s3d.polygon(6, CELL_FLAT), THICKNESS + 2 * CHAMFER_DISTANCE)
hex_cutters = s3d.at(hex_cutter, on=s3d.grid(5, 7, HEX_WIDTH, 0.75 * HEX_HEIGHT, stagger=True), z=-CHAMFER_DISTANCE)
s3d.cut(base, hex_cutters)