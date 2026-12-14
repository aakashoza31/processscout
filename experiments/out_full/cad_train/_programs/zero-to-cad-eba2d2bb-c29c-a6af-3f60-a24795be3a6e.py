import sand3d as s3d

OUTER_DIAMETER = 80.0
WALL_THICKNESS = 4.0
CAP_HEIGHT = 25.0
RIB_HEIGHT = 6.0
RIB_WIDTH = 8.0
RIB_COUNT = 12
COUNTERBORE_DIAMETER = 12.0
COUNTERBORE_DEPTH = 6.0
BOLT_HOLE_DIAMETER = 6.0
CHAMFER_SIZE = 1.0
RIB_OVERLAP = 0.5

inner_diameter = OUTER_DIAMETER - 2 * WALL_THICKNESS
rib_center_radius = OUTER_DIAMETER / 2 + RIB_HEIGHT / 2 - RIB_OVERLAP

part = s3d.tube("Part", OUTER_DIAMETER, inner_diameter, CAP_HEIGHT)
ribs = s3d.at(
    s3d.extrude("rib", s3d.rect(RIB_HEIGHT, RIB_WIDTH), CAP_HEIGHT),
    on=s3d.ring(RIB_COUNT, rib_center_radius),
)
s3d.join(part, ribs)
