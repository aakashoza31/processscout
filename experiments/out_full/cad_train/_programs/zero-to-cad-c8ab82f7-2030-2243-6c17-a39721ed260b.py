import sand3d as s3d

HEX_RADIUS = 30
HEX_DIAMETER = HEX_RADIUS * 2
EXTRUDE_HEIGHT = 20
FILLET_RADIUS = 2
MOUNT_HOLE_DIA = 5
CLEARANCE = 0.5
MOUNT_HOLE_PITCH = 40
CENTRAL_BOSS_DIA = 12
BOSS_HEIGHT = 8
SLOT_WIDTH = 4
SLOT_LENGTH = 30
SLOT_DEPTH = EXTRUDE_HEIGHT
RIB_WIDTH = 10
RIB_HEIGHT = 5
RIB_SPACING = 20
CHAMFER_DISTANCE = 0.5

base = s3d.extrude("Base", s3d.polygon(6, HEX_DIAMETER), EXTRUDE_HEIGHT)
s3d.fillet(base, FILLET_RADIUS, edges="side")
s3d.hole(base, MOUNT_HOLE_DIA + CLEARANCE, on=s3d.ring(3, MOUNT_HOLE_PITCH / 2))
boss = s3d.at(s3d.cylinder("Boss", CENTRAL_BOSS_DIA, BOSS_HEIGHT), z=EXTRUDE_HEIGHT)
s3d.join(base, boss)
slot = s3d.at(s3d.extrude("Slot", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), SLOT_DEPTH), z=BOSS_HEIGHT)
s3d.cut(base, slot)
rib = s3d.at(s3d.extrude("Rib", s3d.rect(RIB_WIDTH, RIB_SPACING), RIB_HEIGHT), z=EXTRUDE_HEIGHT + BOSS_HEIGHT - RIB_HEIGHT)
s3d.join(base, rib)
s3d.chamfer(base, CHAMFER_DISTANCE, edges="top", angle=45)