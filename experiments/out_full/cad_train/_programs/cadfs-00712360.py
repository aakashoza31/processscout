import sand3d as s3d
import math

THICKNESS = 2.54
BASE_Z = 25.4
OUTER_RADIUS = 24.003
OUTER_INNER_RADIUS = 22.85
RIM_RADIUS = 21.24
RIM_INNER_RADIUS = 19.88
MIDDLE_OUTER_RADIUS = 13.41
MIDDLE_INNER_RADIUS = 12.26
HUB_OUTER_RADIUS = 4.16
HUB_INNER_RADIUS = 3.05
SPOKE_WIDTH = 1.143
FRAME_RADIUS = 10.62
FRAME_INNER = 8.18


def band(name, outer, inner):
    return s3d.tube(name, 2 * outer, 2 * inner, THICKNESS)

outer_rim = band("outer_rim", OUTER_RADIUS, OUTER_INNER_RADIUS)
inner_rim = band("inner_rim", RIM_RADIUS, RIM_INNER_RADIUS)
middle_ring = band("middle_ring", MIDDLE_OUTER_RADIUS, MIDDLE_INNER_RADIUS)
central_hub = band("central_hub", HUB_OUTER_RADIUS, HUB_INNER_RADIUS)
outer_ties = s3d.at(s3d.box("outer_tie", OUTER_INNER_RADIUS - RIM_INNER_RADIUS, SPOKE_WIDTH, THICKNESS), on=s3d.ring(8, (OUTER_INNER_RADIUS + RIM_INNER_RADIUS) / 2))
frame_side = s3d.at(s3d.box("inner_frame", FRAME_RADIUS * 2 ** 0.5, SPOKE_WIDTH, THICKNESS), on=s3d.ring(4, FRAME_RADIUS / 2 ** 0.5, start=45), rz=90)
radial_webs = s3d.at(s3d.box("radial_web", MIDDLE_INNER_RADIUS - FRAME_INNER, SPOKE_WIDTH, THICKNESS), on=s3d.ring(4, (FRAME_INNER + MIDDLE_INNER_RADIUS) / 2))
hub_spokes = s3d.at(s3d.box("hub_spoke", MIDDLE_INNER_RADIUS - HUB_OUTER_RADIUS, SPOKE_WIDTH, THICKNESS), on=s3d.ring(4, (HUB_OUTER_RADIUS + MIDDLE_INNER_RADIUS) / 2))
result = s3d.join(outer_rim, inner_rim, middle_ring, central_hub, outer_ties, frame_side, radial_webs, hub_spokes)
