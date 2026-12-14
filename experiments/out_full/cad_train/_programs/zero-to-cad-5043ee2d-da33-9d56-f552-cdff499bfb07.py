import sand3d as s3d
import math

CORE_LENGTH = 80.0
CORE_WIDTH = 40.0
CORE_HEIGHT = 20.0
DRAFT_ANGLE = 5.0
RIB_THICKNESS = 4.0
RIB_HEIGHT = 12.0
RIB_DEPTH = 8.0
RIB_PITCH = 20.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_OFFSET = 6.0
EDGE_CHAMFER = 1.0

taper = math.tan(math.radians(DRAFT_ANGLE))
available_length = CORE_LENGTH - 2 * MOUNT_HOLE_OFFSET
rib_count = int(available_length // RIB_PITCH)
spacing = available_length / (rib_count + 1)
positions = [MOUNT_HOLE_OFFSET + spacing * (i + 1) for i in range(rib_count)]
core = s3d.extrude("Core", s3d.rect(CORE_WIDTH, CORE_HEIGHT), CORE_LENGTH, taper=-DRAFT_ANGLE)
s3d.chamfer(core, EDGE_CHAMFER, edges="top bottom")
cutter = s3d.box("Pocket cutter", RIB_THICKNESS, RIB_DEPTH + EDGE_CHAMFER, RIB_HEIGHT)
for pos in positions:
    side_y = CORE_HEIGHT / 2 + pos * taper
    placed = s3d.at(s3d.copy(cutter), x=0, y=side_y - (RIB_DEPTH + EDGE_CHAMFER) / 2, z=pos - RIB_HEIGHT / 2)
    s3d.cut(core, placed)
s3d.delete(cutter)
