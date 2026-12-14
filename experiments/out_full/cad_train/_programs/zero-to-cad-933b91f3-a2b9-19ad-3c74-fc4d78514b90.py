import sand3d as s3d

OUTER_RADIUS = 40.0
THICKNESS = 8.0
LIP_FILLET_RADIUS = 3.0
MOUNT_HOLE_DIAMETER = 8.0
COUNTERBORE_DIAMETER = 14.0
COUNTERBORE_DEPTH = 3.0
SLOT_WIDTH = 12.0
SLOT_LENGTH = 30.0
SLOT_DEPTH = 4.0
POCKET_WIDTH = 10.0
POCKET_HEIGHT = 20.0
POCKET_DEPTH = 2.0
RIB_WIDTH = 4.0
RIB_HEIGHT = 15.0
RIB_THICKNESS = 2.0
RIB_SPACING = 20.0
CHAMFER_DISTANCE = 0.8
BOSS_DIAMETER = 18.0
BOSS_HEIGHT = 3.0

base_side_height = THICKNESS - LIP_FILLET_RADIUS
fillet_center_radius = OUTER_RADIUS - LIP_FILLET_RADIUS
profile = s3d.poly([(0, 0), (OUTER_RADIUS, 0), (OUTER_RADIUS, base_side_height), s3d.arc(center=(fillet_center_radius, base_side_height), r=LIP_FILLET_RADIUS, start=0, end=90), (0, THICKNESS)])
base = s3d.revolve("Base", profile)
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT), z=THICKNESS)
s3d.join(base, boss)
rib_x = OUTER_RADIUS - RIB_SPACING
ribs = [s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_HEIGHT, RIB_THICKNESS), x=x, y=y, z=THICKNESS) for x in (rib_x, -rib_x) for y in (RIB_HEIGHT / 2, -RIB_HEIGHT / 2)]
s3d.join(base, ribs)
s3d.hole(base, MOUNT_HOLE_DIAMETER, cbore=(COUNTERBORE_DIAMETER, COUNTERBORE_DEPTH))
s3d.pocket(base, s3d.rect(SLOT_WIDTH, SLOT_LENGTH), depth=SLOT_DEPTH, on=base.face("top"))
s3d.pocket(base, s3d.rect(POCKET_WIDTH, POCKET_HEIGHT), depth=POCKET_DEPTH, on=base.face("bottom"))
s3d.chamfer(base, CHAMFER_DISTANCE, edges="bottom")