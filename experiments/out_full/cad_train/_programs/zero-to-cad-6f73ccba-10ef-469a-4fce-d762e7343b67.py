import sand3d as s3d
import math

MAX_DIM = 100.0
DISC_RADIUS = 45.0
DISC_THICKNESS = 8.0
HUB_RADIUS = 12.0
HUB_HEIGHT = 12.0
POCKET_WIDTH = 4.0
POCKET_DEPTH = 3.0
RIB_COUNT = 8
RIB_WIDTH = 5.0
RIB_HEIGHT = DISC_THICKNESS - POCKET_DEPTH
RIB_LENGTH = DISC_RADIUS - HUB_RADIUS - POCKET_WIDTH
CHAMFER_DIM = 0.5
HOLE_RADIUS = 2.5
HOLE_OFFSET = HUB_RADIUS / 2.0

result = s3d.cylinder("BaseDisc", DISC_RADIUS * 2, DISC_THICKNESS)
outer = s3d.cylinder("PocketOuter", DISC_RADIUS * 2, POCKET_DEPTH)
inner = s3d.cylinder("PocketInner", (DISC_RADIUS - POCKET_WIDTH) * 2, POCKET_DEPTH + HUB_HEIGHT + DISC_THICKNESS)
annulus = s3d.cut(outer, inner)
annulus = s3d.at(annulus, z=DISC_THICKNESS - POCKET_DEPTH)
s3d.cut(result, annulus)
hub = s3d.cylinder("Hub", HUB_RADIUS * 2, HUB_HEIGHT)
s3d.join(result, hub)
rib = s3d.extrude("Rib", s3d.rect(RIB_LENGTH, RIB_WIDTH), RIB_HEIGHT)
ribs = s3d.at(rib, on=s3d.ring(RIB_COUNT, HUB_RADIUS + RIB_LENGTH / 2))
s3d.join(result, ribs)
s3d.hole(result, HOLE_RADIUS * 2, on=s3d.ring(4, HOLE_OFFSET))
s3d.chamfer(result, CHAMFER_DIM, edges="top", angle=25)
