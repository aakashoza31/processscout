import sand3d as s3d

WIDTH_BASE = 70.0
HEIGHT_BASE = 30.0
THICKNESS_BASE = 8.0
RIB_WIDTH = 12.0
RIB_LENGTH = 20.0
RIB_HEIGHT = 5.0
RIB2_WIDTH = 8.0
RIB2_LENGTH = 12.0
RIB2_HEIGHT = 4.0
FILLET_RADIUS = 0.8
HOLE_DIAMETER = 4.0
HOLE_OFFSET_X = 10.0
HOLE_OFFSET_Y = 8.0
COUNTERBORE_DIAMETER = 6.0
COUNTERBORE_DEPTH = 4.0
THROUGH_HOLE_DIAMETER = 3.0
SLOT_WIDTH = 6.0
SLOT_LENGTH = 15.0
SLOT_DEPTH = 2.0
BOSS_DIAMETER = 6.0
BOSS_HEIGHT = 4.0

plate = s3d.extrude("base", s3d.rect(WIDTH_BASE, HEIGHT_BASE, r=FILLET_RADIUS), THICKNESS_BASE)
main_rib_y = HEIGHT_BASE / 2 - RIB_LENGTH / 2
main_rib = s3d.at(s3d.box("main rib", RIB_WIDTH, RIB_LENGTH, RIB_HEIGHT), y=main_rib_y, z=THICKNESS_BASE)
secondary_rib_y = -HEIGHT_BASE / 2 + RIB2_LENGTH / 2
secondary_rib = s3d.at(s3d.box("secondary rib", RIB2_WIDTH, RIB2_LENGTH, RIB2_HEIGHT), y=secondary_rib_y, z=THICKNESS_BASE)
s3d.join(plate, main_rib, secondary_rib)
mounts = s3d.grid(2, 2, WIDTH_BASE - 2 * HOLE_OFFSET_X, HEIGHT_BASE - 2 * HOLE_OFFSET_Y)
s3d.hole(plate, HOLE_DIAMETER, on=mounts)
s3d.hole(plate, THROUGH_HOLE_DIAMETER)
s3d.hole(plate, COUNTERBORE_DIAMETER, depth=COUNTERBORE_DEPTH, on=s3d.Frame((0, 0, 0), normal=(0, 0, 1)), cbore=(COUNTERBORE_DIAMETER, COUNTERBORE_DEPTH))
slot = s3d.at(s3d.box("slot tool", SLOT_WIDTH, SLOT_LENGTH, SLOT_DEPTH), y=main_rib_y, z=THICKNESS_BASE + RIB_HEIGHT - SLOT_DEPTH)
s3d.cut(plate, slot)
boss = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), y=main_rib_y, z=THICKNESS_BASE + RIB_HEIGHT)
s3d.join(plate, boss)