import sand3d as s3d
import math

HUB_RADIUS = 20.0
HUB_HEIGHT = 8.0
RIB_LENGTH = 30.0
RIB_THICKNESS = 6.0
FILLET_RADIUS_ROOT = 2.0
RIB_COUNT = 5
OVERLAP = 0.5

rib_start = HUB_RADIUS - OVERLAP
rib_end = rib_start + RIB_LENGTH
r = FILLET_RADIUS_ROOT
half = RIB_THICKNESS / 2
lower_y = -half + r
upper_y = half - r
rib_profile = s3d.poly([
    s3d.arc(center=(rib_start + r, lower_y), r=r, start=180, end=270),
    (rib_end, -half),
    (rib_end, half),
    (rib_start + r, half),
    s3d.arc(center=(rib_start + r, upper_y), r=r, start=90, end=180),
])
hub = s3d.cylinder("hub", HUB_RADIUS * 2, HUB_HEIGHT)
rib = s3d.extrude("rib", rib_profile, HUB_HEIGHT)
ribs = s3d.at(rib, on=s3d.ring(RIB_COUNT, 0, start=0))
s3d.join(hub, ribs)
