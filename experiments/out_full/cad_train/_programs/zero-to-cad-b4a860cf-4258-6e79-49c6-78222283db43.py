import sand3d as s3d

OUTER_RADIUS = 48.0
DISK_THICKNESS = 8.0
BOSS_RADIUS = 12.0
BOSS_HEIGHT = 6.0
RIB_COUNT = 6
RIB_THICKNESS = 3.0
RIB_HEIGHT = 2.5
HOLE_DIAMETER = 4.0
HOLE_OFFSET = OUTER_RADIUS - 10.0
MOUNT_HOLE_COUNT = 4
CHAMFER_SIZE = 1.0
VENT_SLOT_WIDTH = 3.0
VENT_SLOT_LENGTH = 15.0
VENT_SLOT_COUNT = 3
VENT_CUT_DEPTH = 5.0

base = s3d.cylinder("Parametric disk", OUTER_RADIUS * 2, DISK_THICKNESS)

forbidden = None

def annular_rib(outer_diameter, inner_diameter):
    rib = s3d.cylinder("raised annular rib", outer_diameter, RIB_HEIGHT)
    s3d.hole(rib, inner_diameter)
    return s3d.at(rib, z=DISK_THICKNESS)

for i in range(1, RIB_COUNT + 1):
    center_radius = BOSS_RADIUS + i * (OUTER_RADIUS - BOSS_RADIUS) / (RIB_COUNT + 1)
    rib_outer = center_radius + RIB_THICKNESS / 2.0
    rib_inner = center_radius - RIB_THICKNESS / 2.0
    base = s3d.join(base, annular_rib(rib_outer * 2, rib_inner * 2))

base = s3d.at(base, z=0)
s3d.hole(base, HOLE_DIAMETER, on=s3d.ring(MOUNT_HOLE_COUNT, HOLE_OFFSET))