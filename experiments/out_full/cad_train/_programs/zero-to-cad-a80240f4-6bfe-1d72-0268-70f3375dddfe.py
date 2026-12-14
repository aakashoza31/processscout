import sand3d as s3d

COVER_LENGTH = 80.0
COVER_WIDTH = 60.0
SHEET_THICKNESS = 5.0
BEVEL_DISTANCE = 3.0
EDGE_CHAMFER = 0.5
SLOT_LENGTH = 50.0
SLOT_WIDTH = 4.0
SLOT_SPACING = 8.0
MARGIN_FROM_EDGE = 6.0
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_OFFSET = 10.0
RIB_THICKNESS = 1.0
RIB_HEIGHT = 2.0
RIB_SPACING = 12.0
CENTRAL_BOSS_WIDTH = 20.0
CENTRAL_BOSS_LENGTH = 30.0
CENTRAL_BOSS_HEIGHT = 2.0
CENTRAL_BOSS_FILLET = 0.8

plate = s3d.extrude("Cover", s3d.poly([(-37, -30), (37, -30), (40, -27), (40, 27), (37, 30), (-37, 30), (-40, 27), (-40, -27)]), SHEET_THICKNESS)
s3d.chamfer(plate, EDGE_CHAMFER, edges="bottom", angle=45)
plate = s3d.at(plate, z=2)
boss = s3d.at(s3d.extrude("Central boss", s3d.rect(CENTRAL_BOSS_LENGTH, CENTRAL_BOSS_WIDTH, r=CENTRAL_BOSS_FILLET), CENTRAL_BOSS_HEIGHT), z=7)
s3d.join(plate, boss)
ribs = s3d.at(s3d.box("Rib", RIB_THICKNESS, SHEET_THICKNESS, RIB_HEIGHT), z=0)
ribs = s3d.at(ribs, on=[s3d.Frame((0, y, 0)) for y in (-24, -12, 0, 12, 24)])
s3d.join(plate, ribs)
slots = s3d.at(s3d.box("Slot cutter", SLOT_LENGTH, SLOT_WIDTH, SHEET_THICKNESS + RIB_HEIGHT + 1), z=1.5)
slots = s3d.at(slots, on=[s3d.Frame((0, y, 0)) for y in (-24, -16, -8, 0, 8, 16, 24)])
s3d.cut(plate, slots)
s3d.hole(plate, MOUNT_HOLE_DIAMETER, depth=9, on=s3d.grid(2, 2, 60, 40).offset(2))