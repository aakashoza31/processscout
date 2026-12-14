import sand3d as s3d
import math
MAX_OUTER_RADIUS = 45
INNER_RADIUS_MIN = 15
HUB_RADIUS = 12
HUB_HEIGHT = 10
RING_HEIGHT = 5
FILLET_RADIUS = 1
HOLE_DIAMETER = 4
HOLE_COUNT = 4
BLADE_COUNT = 8
TAB_WIDTH = 8
TAB_HEIGHT = 12
TAB_THICKNESS = 4

sampled_radius = (MAX_OUTER_RADIUS + INNER_RADIUS_MIN) / 2
profile = [(0, 0), (HUB_RADIUS, 0), (HUB_RADIUS, HUB_HEIGHT), (sampled_radius, HUB_HEIGHT), (sampled_radius, HUB_HEIGHT + RING_HEIGHT), (0, HUB_HEIGHT + RING_HEIGHT)]
impeller = s3d.revolve("Impeller", profile)
s3d.hole(impeller, HOLE_DIAMETER, on=s3d.ring(HOLE_COUNT, HUB_RADIUS / 2).move(z=HUB_HEIGHT + RING_HEIGHT), depth=HUB_HEIGHT + RING_HEIGHT + TAB_THICKNESS)
tab = s3d.at(s3d.box("Tab", TAB_WIDTH, TAB_HEIGHT, TAB_THICKNESS), z=HUB_HEIGHT + RING_HEIGHT)
s3d.join(impeller, tab)