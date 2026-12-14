import sand3d as s3d
import math

OUTER_DIAMETER = 80.0
INNER_DIAMETER = 30.0
BLOCK_HEIGHT = 40.0
POCKET_RADIUS = 20.0
POCKET_DEPTH = 15.0
CHAMFER_ANGLE = 33.0
MOUNT_HOLE_DIA = 6.0
MOUNT_HOLE_DISTANCE = 50.0
RIB_THICKNESS = 3.0
RIB_HEIGHT = 10.0

body = s3d.cylinder("Body", OUTER_DIAMETER, BLOCK_HEIGHT)
s3d.hole(body, INNER_DIAMETER)
pocket_run = min(POCKET_DEPTH * math.tan(math.radians(CHAMFER_ANGLE)), POCKET_DEPTH / 2)
pocket_end_radius = max(POCKET_RADIUS - POCKET_DEPTH * math.tan(math.radians(CHAMFER_ANGLE)), 0.01)
pocket_profile = [(0, 0), (pocket_end_radius, 0), (POCKET_RADIUS, pocket_run), (POCKET_RADIUS, POCKET_DEPTH - pocket_run), (pocket_end_radius, POCKET_DEPTH), (0, POCKET_DEPTH)]
pocket = s3d.revolve("Pocket cutter", pocket_profile)
pocket = s3d.at(pocket, x=OUTER_DIAMETER / 2 - POCKET_DEPTH, z=BLOCK_HEIGHT / 2, ry=90)
s3d.cut(body, pocket)
s3d.hole(body, MOUNT_HOLE_DIA, on=s3d.ring(4, OUTER_DIAMETER / 2 - MOUNT_HOLE_DISTANCE / 2))
rib = s3d.extrude("Rib", s3d.rect(RIB_THICKNESS, RIB_HEIGHT), RIB_THICKNESS)
def rib_tier(z):
    return s3d.at(s3d.copy(rib), on=s3d.ring(6, INNER_DIAMETER / 2 - RIB_THICKNESS / 2 + 0.01), z=z)
tiers = [rib_tier(BLOCK_HEIGHT), rib_tier(BLOCK_HEIGHT + RIB_THICKNESS), rib_tier(BLOCK_HEIGHT + 2 * RIB_THICKNESS), rib_tier(BLOCK_HEIGHT + 3 * RIB_THICKNESS), rib_tier(BLOCK_HEIGHT + 4 * RIB_THICKNESS), rib_tier(BLOCK_HEIGHT + 5 * RIB_THICKNESS)]
s3d.delete(rib)
s3d.join(body, tiers)
