import sand3d as s3d
import math

OUTER_DIAMETER = 80.0
WALL_THICKNESS = 5.0
TUBE_LENGTH = 60.0
OCTAGON_DIAMETER = 8.0
NUM_HOLES = 12
CHAMFER_DISTANCE = 1.0

part = s3d.cylinder("Part", OUTER_DIAMETER, TUBE_LENGTH)
cavity = s3d.at(s3d.cylinder("closed cavity", OUTER_DIAMETER - 2 * WALL_THICKNESS, TUBE_LENGTH - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(part, cavity)
profile = s3d.offset(s3d.polygon(8, OCTAGON_DIAMETER), -CHAMFER_DISTANCE)
cutter = s3d.extrude("through-hole cutter", profile, TUBE_LENGTH + 2 * WALL_THICKNESS)
angle = OUTER_DIAMETER / 2 - WALL_THICKNESS / 2
cutter = s3d.at(cutter, x=NUM_HOLES * math.cos(math.radians(angle)), y=NUM_HOLES * math.sin(math.radians(angle)), z=-WALL_THICKNESS)
s3d.cut(part, cutter)