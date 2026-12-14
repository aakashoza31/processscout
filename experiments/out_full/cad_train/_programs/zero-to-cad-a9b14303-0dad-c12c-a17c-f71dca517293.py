import sand3d as s3d
import math

PULLEY_OUTER_RADIUS = 40.0
PULLEY_THICKNESS = 15.0
HUB_RADIUS = 15.0
KEYWAY_WIDTH = 6.0
KEYWAY_LENGTH = 30.0
KEYWAY_DEPTH = 8.0
HOLE_DIAMETER = 5.0
HOLE_COUNT = 4
HOLE_OFFSET_RADIUS = HUB_RADIUS - 5.0
CHAMFER_SIZE = 1.0

shift = (PULLEY_OUTER_RADIUS + math.sqrt(2) * PULLEY_OUTER_RADIUS / 2) / 2
pulley = s3d.extrude("Pulley", s3d.poly([(-shift, -shift), (PULLEY_OUTER_RADIUS - shift, -shift), s3d.arc(center=(PULLEY_OUTER_RADIUS / 2 - shift, PULLEY_OUTER_RADIUS / 2 - shift), r=math.sqrt(2) * PULLEY_OUTER_RADIUS / 2, start=-45, end=135)]), PULLEY_THICKNESS)
s3d.hole(pulley, HUB_RADIUS * 2, on=(-shift, -shift))
keyway = s3d.at(s3d.box("keyway cutter", KEYWAY_LENGTH, KEYWAY_WIDTH, KEYWAY_DEPTH + CHAMFER_SIZE * 2), x=PULLEY_OUTER_RADIUS - KEYWAY_DEPTH / 2 - shift, y=-shift, z=PULLEY_THICKNESS - KEYWAY_DEPTH / 2)
s3d.cut(pulley, keyway)
s3d.chamfer(pulley, CHAMFER_SIZE, edges="side", angle=1)