import sand3d as s3d
import math

OUTER_RADIUS = 2.07
HUB_RADIUS = 0.745
BORE_RADIUS = 0.55
RIM_INNER_RADIUS = 1.75
THICKNESS = 1.0
SPOKE_COUNT = 6
SPOKE_WIDTH_ANGLE = math.degrees(math.radians(18))

WHEEL_DIAMETER = 2 * OUTER_RADIUS
BORE_DIAMETER = 2 * BORE_RADIUS
HUB_DIAMETER = 2 * HUB_RADIUS
RIM_INNER_DIAMETER = 2 * RIM_INNER_RADIUS
OPENING_ANGLE = 360 / SPOKE_COUNT - SPOKE_WIDTH_ANGLE
OPENING_START = 360 / (2 * SPOKE_COUNT) - OPENING_ANGLE / 2
OPENING_END = 360 / (2 * SPOKE_COUNT) + OPENING_ANGLE / 2

wheel = s3d.cylinder("Wheel", WHEEL_DIAMETER, THICKNESS)
s3d.hole(wheel, BORE_DIAMETER)
opening_profile = [
    s3d.arc(center=(0, 0), r=RIM_INNER_RADIUS, start=OPENING_START, end=OPENING_END),
    (HUB_RADIUS * math.cos(math.radians(OPENING_END)), HUB_RADIUS * math.sin(math.radians(OPENING_END))),
    s3d.arc(center=(0, 0), r=HUB_RADIUS, start=OPENING_END, end=OPENING_START),
    (RIM_INNER_RADIUS * math.cos(math.radians(OPENING_START)), RIM_INNER_RADIUS * math.sin(math.radians(OPENING_START))),
]
opening = s3d.extrude("Opening", s3d.poly(opening_profile), THICKNESS + 2)
opening = s3d.at(opening, z=-1)
s3d.cut(wheel, s3d.at(opening, on=s3d.ring(SPOKE_COUNT, 0)))