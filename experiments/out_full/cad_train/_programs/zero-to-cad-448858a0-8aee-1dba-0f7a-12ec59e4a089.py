import sand3d as s3d
import math

COVER_RADIUS = 40
COVER_THICKNESS = 5
COVER_HEIGHT = 20
RIB_WIDTH = 2
RIB_LENGTH = 2
RIB_COUNT = 12
VENT_TRIANGLE_SIDE = 6
VENT_DEPTH = COVER_THICKNESS + 1
VENT_COUNT = 8
CHAMFER_SIZE = 0.5

cover = s3d.cylinder("Cover", 2 * COVER_RADIUS, COVER_HEIGHT)
inner = s3d.cylinder("Inner", 2 * (COVER_RADIUS - COVER_THICKNESS), COVER_HEIGHT)
s3d.cut(cover, inner)
ribs = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_LENGTH, COVER_HEIGHT), on=s3d.ring(RIB_COUNT, COVER_RADIUS - COVER_THICKNESS - RIB_WIDTH / 2), z=10)
s3d.join(cover, ribs)
vent_profile = s3d.poly([(-VENT_TRIANGLE_SIDE / 2, 0), (VENT_TRIANGLE_SIDE / 2, 0), (0, VENT_TRIANGLE_SIDE * math.sqrt(3) / 2)])
vent = s3d.extrude("Vent", vent_profile, VENT_DEPTH)
vent = s3d.at(vent, x=COVER_RADIUS - VENT_DEPTH / 2, z=COVER_HEIGHT / 2, ry=90)
vents = s3d.at(vent, on=s3d.ring(VENT_COUNT, 0))
s3d.cut(cover, vents)
s3d.chamfer(cover, CHAMFER_SIZE, angle=30)