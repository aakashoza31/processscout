import sand3d as s3d
import math

BLOCK_LENGTH = 80.0
BLOCK_WIDTH = 60.0
BLOCK_HEIGHT = 20.0
HEX_FLAT_TO_FLAT = 30.0
CHAMFER_DISTANCE = 1.0
MOUNT_HOLE_DIA = 5.0
MOUNT_SPACING = 40.0
RIB_THICKNESS = 5.0
RIB_HEIGHT = 5.0
POCKET_DEPTH = 8.0
POCKET_WIDTH = 20.0
POCKET_LENGTH = 30.0

base_z = BLOCK_HEIGHT / 2 - RIB_HEIGHT - CHAMFER_DISTANCE / 2
base = s3d.box("parametric part", BLOCK_LENGTH, BLOCK_WIDTH, BLOCK_HEIGHT)
base = s3d.at(base, z=base_z)
s3d.chamfer(base, CHAMFER_DISTANCE)
s3d.hole(base, MOUNT_HOLE_DIA, on=s3d.grid(2, 1, MOUNT_SPACING))
hex_tool = s3d.extrude("hex cutter", s3d.polygon(6, 2 * HEX_FLAT_TO_FLAT / math.sqrt(3)), BLOCK_HEIGHT + 2 * CHAMFER_DISTANCE, both=True)
hex_tool = s3d.at(hex_tool, rz=30, z=base_z + BLOCK_HEIGHT / 2)
s3d.cut(base, hex_tool)
rib_a = s3d.box("bottom rib", BLOCK_LENGTH / 2, RIB_THICKNESS, RIB_HEIGHT + CHAMFER_DISTANCE)
rib_a = s3d.at(rib_a, x=-BLOCK_WIDTH / 4)
rib_b = s3d.box("bottom rib", BLOCK_LENGTH / 2, RIB_THICKNESS, RIB_HEIGHT + CHAMFER_DISTANCE)
rib_b = s3d.at(rib_b, x=BLOCK_WIDTH / 4)
s3d.join(base, rib_a, rib_b)
pocket_tool = s3d.box("pocket cutter", POCKET_DEPTH + CHAMFER_DISTANCE, POCKET_LENGTH, POCKET_WIDTH)
pocket_tool = s3d.at(pocket_tool, x=BLOCK_LENGTH / 2 - (POCKET_DEPTH + CHAMFER_DISTANCE) / 2, z=base_z + BLOCK_HEIGHT / 2)
s3d.cut(base, pocket_tool)