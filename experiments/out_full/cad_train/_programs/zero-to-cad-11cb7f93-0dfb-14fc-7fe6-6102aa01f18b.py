import sand3d as s3d

PLATE_LENGTH = 100.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 5.0
RIB_HEIGHT = 3.0
RIB_THICKNESS = 2.0
CHAMFER_SIZE = 0.5
HOLE_DIAMETER = 4.0
COUNTERBORE_DIAMETER = 7.0
COUNTERBORE_DEPTH = 2.0
HOLE_SPACING = 15.0
NUM_HOLES = 5
BOSS_DIAMETER = 10.0
BOSS_HEIGHT = 2.0
BACK_RIB_HEIGHT = 2.0
BACK_RIB_THICKNESS = 1.5
SLOT_LENGTH = 30.0
SLOT_WIDTH = 4.0
SLOT_OFFSET = 10.0

plate = s3d.box("Plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
front_rib = s3d.extrude("Outer rib", s3d.rect(PLATE_LENGTH, PLATE_WIDTH), RIB_HEIGHT)
front_opening = s3d.extrude("Rib opening", s3d.rect(PLATE_LENGTH - 2 * RIB_THICKNESS, PLATE_WIDTH - 2 * RIB_THICKNESS), RIB_HEIGHT)
front_rib = s3d.cut(front_rib, front_opening)
front_rib = s3d.at(front_rib, z=PLATE_THICKNESS)
s3d.join(plate, front_rib)
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT), z=PLATE_THICKNESS)
s3d.join(plate, boss)
back_rib = s3d.extrude("Back rib", s3d.rect(PLATE_LENGTH, PLATE_WIDTH), BACK_RIB_HEIGHT, both=True)
back_opening = s3d.extrude("Back rib opening", s3d.rect(PLATE_LENGTH - 2 * BACK_RIB_THICKNESS, PLATE_WIDTH - 2 * BACK_RIB_THICKNESS), BACK_RIB_HEIGHT + CHAMFER_SIZE * 4, both=True)
back_rib = s3d.cut(back_rib, back_opening)
back_rib = s3d.at(back_rib, z=-BACK_RIB_HEIGHT / 2)
s3d.join(plate, back_rib)
slot_y = -PLATE_WIDTH / 2 + SLOT_OFFSET + SLOT_WIDTH / 2
slot = s3d.extrude("Underside slot", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), BACK_RIB_HEIGHT + CHAMFER_SIZE * 4)
slot = s3d.at(slot, y=slot_y, z=-BACK_RIB_HEIGHT)
s3d.cut(plate, slot)
s3d.chamfer(plate, CHAMFER_SIZE, angle=45)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(NUM_HOLES, 1, HOLE_SPACING), cbore=(COUNTERBORE_DIAMETER, COUNTERBORE_DEPTH))