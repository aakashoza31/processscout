import sand3d as s3d

COVER_WIDTH = 80.0
COVER_LENGTH = 80.0
COVER_THICKNESS = 5.0
FILLET_RADIUS = 2.0
RIM_CHAMFER = 1.0
BOSS_RADIUS = 10.0
BOSS_HEIGHT = 6.0
COUNTERSINK_DIAMETER = 15.0
COUNTERSINK_DEPTH = 3.0
CSK_ANGLE = 82.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = 2.0
VENT_SLOT_WIDTH = 6.0
VENT_SLOT_LENGTH = 30.0
VENT_SLOT_SPACING = 20.0
MOUNT_HOLE_DIA = 4.0
MOUNT_HOLE_OFFSET = 10.0

cover = s3d.extrude("cover", s3d.rect(COVER_WIDTH, COVER_LENGTH), COVER_THICKNESS)
s3d.chamfer(cover, RIM_CHAMFER, angle=30)
boss = s3d.cylinder("central boss", BOSS_RADIUS * 2, BOSS_HEIGHT)
s3d.fillet(boss, FILLET_RADIUS / 2)
s3d.join(cover, boss)
s3d.hole(cover, COUNTERSINK_DIAMETER, on=(0, 0))
vents = s3d.extrude("vent recess", s3d.rect(VENT_SLOT_LENGTH, VENT_SLOT_WIDTH), 2.0)
vents = s3d.at(vents, on=s3d.ring(4, VENT_SLOT_SPACING), z=COVER_THICKNESS - 2.0)
s3d.cut(cover, vents)
rib_x = s3d.at(s3d.extrude("horizontal underside rib", s3d.rect(COVER_WIDTH - 20.0, RIB_THICKNESS), RIB_HEIGHT), z=-RIB_HEIGHT)
rib_y = s3d.at(s3d.extrude("vertical underside rib", s3d.rect(RIB_THICKNESS, COVER_LENGTH - 20.0), RIB_HEIGHT), z=-RIB_HEIGHT)
s3d.join(cover, rib_x, rib_y)
s3d.hole(cover, MOUNT_HOLE_DIA, on=s3d.grid(2, 2, MOUNT_HOLE_OFFSET * 2, MOUNT_HOLE_OFFSET * 2))
cover = s3d.at(cover, z=2.0)