import sand3d as s3d
import math

OUTER_DIAMETER = 80.0
INNER_DIAMETER = 60.0
HEIGHT = 30.0
DRAFT_ANGLE_DEG = 3.0
RIB_COUNT = 12
RIB_WIDTH = 5.0
RIB_RADIAL = 4.0
RIB_LENGTH = 20.0
RIB_BOTTOM_OFFSET = 5.0
CHAMFER_DISTANCE = 0.5

outer_radius = OUTER_DIAMETER / 2
inner_radius = INNER_DIAMETER / 2
draft_offset = HEIGHT * math.tan(math.radians(DRAFT_ANGLE_DEG))
outer_top_radius = outer_radius + draft_offset

shell = s3d.extrude("shell", s3d.circle(OUTER_DIAMETER), HEIGHT, taper=-DRAFT_ANGLE_DEG)
s3d.hole(shell, INNER_DIAMETER, depth=HEIGHT)
ribs = s3d.at(
    s3d.box("rib", RIB_RADIAL, RIB_LENGTH, RIB_WIDTH),
    on=s3d.ring(RIB_COUNT, outer_radius + RIB_RADIAL / 2),
    z=RIB_BOTTOM_OFFSET - RIB_WIDTH / 2,
)
s3d.join(shell, ribs)
s3d.chamfer(shell, CHAMFER_DISTANCE, edges="all", angle=30)