import sand3d as s3d
import math

OUTER_RADIUS = 11.0
RIM_INNER_RADIUS = 7.5
HUB_RADIUS = 3.0
SPOKE_WIDTH = 2.0
THICKNESS = 8.5
AXIAL_OFFSET = 25.0
CENTER_HOLE_RADIUS = 1.5

mean_spoke_radius = (HUB_RADIUS + RIM_INNER_RADIUS) / 2
half_spoke_angle = math.degrees(math.asin(SPOKE_WIDTH / (2 * mean_spoke_radius)))
sector_start = half_spoke_angle
sector_end = 120 - half_spoke_angle
wheel = s3d.cylinder("Wheel", 2 * OUTER_RADIUS, THICKNESS)
sector = s3d.poly([s3d.arc(r=RIM_INNER_RADIUS, start=sector_start, end=sector_end), s3d.arc(r=HUB_RADIUS, start=sector_end, end=sector_start + 360)])
sector_tool = s3d.at(s3d.extrude("Opening", sector, THICKNESS + 2), z=-1)
wheel = s3d.cut(wheel, s3d.at(sector_tool, on=s3d.ring(3, 0, start=90)))