import sand3d as s3d

BASE_RADIUS = 20
HEX_RADIUS = 30
CLAMP_LENGTH = 80
BOSS_RADIUS = 8
BOSS_HEIGHT = 20
SLOT_WIDTH = 10
SLOT_LENGTH = 30
SLOT_DEPTH = 12
MOUNT_HOLE_DIA = 4
MOUNT_SPACING = 35
RIB_HEIGHT = 6
RIB_THICKNESS = 3
CHAMFER_DIST = 1

body = s3d.loft("clamp_body",
    s3d.at(s3d.polygon(6, 2 * HEX_RADIUS), z=0),
    s3d.at(s3d.circle(2 * BASE_RADIUS), z=CLAMP_LENGTH))
# The paired side openings are rectangular cuts extending through the body height.
slot = s3d.box("side_slot", SLOT_LENGTH, SLOT_DEPTH, CLAMP_LENGTH)
slot = s3d.at(slot, y=HEX_RADIUS - SLOT_DEPTH / 2)
s3d.cut(body, slot, s3d.transform(s3d.copy(slot), mirror="y"))
# Mounting bores lie near the outer edge of the upper taper.
s3d.hole(body, MOUNT_HOLE_DIA, on=[(0, MOUNT_SPACING / 2), (0, -MOUNT_SPACING / 2)], depth=CLAMP_LENGTH + RIB_HEIGHT + BASE_RADIUS)
rib = s3d.box("top_rib", RIB_THICKNESS, CLAMP_LENGTH, RIB_HEIGHT)
rib = s3d.at(rib, z=CLAMP_LENGTH)
s3d.join(body, rib)
s3d.chamfer(body, CHAMFER_DIST, angle=5)