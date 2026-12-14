import sand3d as s3d
INNER_DIA = 16.0
OUTER_DIA = 30.0
THICKNESS = 10.0
SLOT_WIDTH = 2.0
SLOT_LENGTH = 5.0
CHAMFER_DIST = 0.8
BOSS_DIA = 4.0
BOSS_HEIGHT = 2.0

collar = s3d.cylinder("Collar", OUTER_DIA, THICKNESS)
s3d.hole(collar, INNER_DIA)
slot_radius = INNER_DIA / 2 + SLOT_LENGTH / 2
slot_profile = s3d.poly([(-SLOT_WIDTH / 2 + CHAMFER_DIST, -SLOT_LENGTH / 2), (SLOT_WIDTH / 2 - CHAMFER_DIST, -SLOT_LENGTH / 2), (SLOT_WIDTH / 2, -SLOT_LENGTH / 2 + CHAMFER_DIST), (SLOT_WIDTH / 2, SLOT_LENGTH / 2 - CHAMFER_DIST), (SLOT_WIDTH / 2 - CHAMFER_DIST, SLOT_LENGTH / 2), (-SLOT_WIDTH / 2 + CHAMFER_DIST, SLOT_LENGTH / 2), (-SLOT_WIDTH / 2, SLOT_LENGTH / 2 - CHAMFER_DIST), (-SLOT_WIDTH / 2, -SLOT_LENGTH / 2 + CHAMFER_DIST)])
slot = s3d.at(s3d.extrude("slot cutter", slot_profile, THICKNESS + THICKNESS * 0.2), z=-THICKNESS * 0.1)
s3d.cut(collar, s3d.at(slot, on=s3d.ring(4, slot_radius)))
bosses = s3d.at(s3d.cylinder("boss", BOSS_DIA, BOSS_HEIGHT), on=s3d.ring(4, INNER_DIA / 2 + SLOT_LENGTH + 3.0, start=45), z=THICKNESS)
s3d.join(collar, bosses)