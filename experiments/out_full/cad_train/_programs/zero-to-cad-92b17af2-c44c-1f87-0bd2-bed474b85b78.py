import sand3d as s3d
import math

BLOCK_LENGTH = 80
BLOCK_WIDTH = 50
BLOCK_HEIGHT = 20
INNER_LENGTH = BLOCK_LENGTH * 0.6
INNER_WIDTH = BLOCK_WIDTH * 0.6
CAVITY_LENGTH = BLOCK_LENGTH * 0.4
CAVITY_WIDTH = BLOCK_WIDTH * 0.3
CAVITY_DEPTH = 8
FILLET_RADIUS = 2
HOLE_DIAMETER = 6
HOLE_SPACING = 30
RIB_WIDTH = 4
RIB_HEIGHT = BLOCK_HEIGHT * 0.8
RIB_DEPTH = 6

base = s3d.loft("Parametric solid",
    s3d.at(s3d.rect(BLOCK_LENGTH, BLOCK_WIDTH), z=0),
    s3d.at(s3d.rect(INNER_LENGTH, INNER_WIDTH), z=BLOCK_HEIGHT))
s3d.pocket(base, s3d.rect(CAVITY_LENGTH, CAVITY_WIDTH, r=FILLET_RADIUS), depth=CAVITY_DEPTH)
s3d.hole(base, HOLE_DIAMETER, on=[(0, 0), (HOLE_SPACING, 0), (HOLE_SPACING / 2, HOLE_SPACING * math.sqrt(3) / 2)])
slope_angle = math.degrees(math.atan((BLOCK_LENGTH - INNER_LENGTH) / (2 * BLOCK_HEIGHT)))
side_center_x = (BLOCK_LENGTH + INNER_LENGTH) / 4
side_center_y = (BLOCK_WIDTH + INNER_WIDTH) / 4
side_center_z = BLOCK_HEIGHT / 2
rib_tool = s3d.extrude("rib pocket tool", s3d.rect(RIB_HEIGHT, RIB_WIDTH), RIB_DEPTH)
side_tools = [
    s3d.at(s3d.copy(rib_tool), x=-side_center_x, z=side_center_z, ry=slope_angle),
    s3d.at(s3d.copy(rib_tool), x=side_center_x, z=side_center_z, ry=-slope_angle),
    s3d.at(s3d.copy(rib_tool), y=-side_center_y, z=side_center_z, rx=-slope_angle),
    s3d.at(s3d.copy(rib_tool), y=side_center_y, z=side_center_z, rx=slope_angle),
]
s3d.delete(rib_tool)
s3d.cut(base, side_tools)
