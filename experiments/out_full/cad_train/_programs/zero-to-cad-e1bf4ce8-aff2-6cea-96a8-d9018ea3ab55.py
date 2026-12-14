import sand3d as s3d
import math

OUTER_RADIUS = 45
THICKNESS = 5
CENTRAL_RADIUS = 15
VENT_WIDTH = 6
VENT_CENTER_RADIUS = 32
NUM_VENTS = 11
CHAMFER_DIST = 0.8
RIB_HEIGHT = 1.5
RIB_OUTER = CENTRAL_RADIUS + 10
RIB_INNER = CENTRAL_RADIUS + 6

base = s3d.cylinder("Base", 2 * OUTER_RADIUS, THICKNESS)
s3d.hole(base, 2 * CENTRAL_RADIUS)
vents = s3d.box("Vent", VENT_WIDTH, THICKNESS + 0.2, THICKNESS + 0.2)
vents = s3d.at(vents, z=THICKNESS / 2)
vents = s3d.at(vents, on=s3d.ring(NUM_VENTS, VENT_CENTER_RADIUS))
s3d.cut(base, vents)
rib = s3d.tube("Rib", 2 * RIB_OUTER, 2 * RIB_INNER, RIB_HEIGHT)
rib = s3d.at(rib, z=THICKNESS - RIB_HEIGHT)
s3d.join(base, rib)
s3d.chamfer(base, CHAMFER_DIST, angle=1)
