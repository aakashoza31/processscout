import sand3d as s3d
import math

HEX_FLAT_TO_FLAT = 80.0
BLOCK_THICKNESS = 30.0
SLOT_WIDTH = 12.0
SLOT_LENGTH = 60.0
CHAMFER_DISTANCE = 2.0
BOSS_DIAMETER = 20.0
BOSS_HEIGHT = 15.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_OFFSET = 15.0
RIB_HEIGHT = 5.0
RIB_THICKNESS = 4.0
RIB_SPACING = 20.0

hex_radius = HEX_FLAT_TO_FLAT / math.sqrt(3)
base = s3d.extrude("HexBlock", s3d.polygon(6, 2 * hex_radius), BLOCK_THICKNESS)
s3d.chamfer(base, CHAMFER_DISTANCE, edges="side")
pocket = s3d.box("RibPocket", RIB_THICKNESS, RIB_HEIGHT, RIB_HEIGHT)
pocket = s3d.at(pocket, z=BLOCK_THICKNESS - RIB_HEIGHT)
s3d.cut(base, s3d.at(pocket, on=s3d.grid(3, 1, RIB_SPACING)))
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT), z=BLOCK_THICKNESS)
s3d.join(base, boss)
s3d.cut(base, s3d.box("Slot", SLOT_LENGTH, SLOT_WIDTH, BLOCK_THICKNESS))
holes = s3d.at(s3d.cylinder("mount holes", MOUNT_HOLE_DIAMETER, 2 * hex_radius), on=[s3d.Frame((0, MOUNT_HOLE_OFFSET, MOUNT_HOLE_OFFSET), (1, 0, 0)), s3d.Frame((0, -MOUNT_HOLE_OFFSET, MOUNT_HOLE_OFFSET), (1, 0, 0))])
s3d.cut(base, holes)
