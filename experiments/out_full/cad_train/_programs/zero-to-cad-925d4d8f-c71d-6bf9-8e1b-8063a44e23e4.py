import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 50.0
PLATE_THICKNESS = 5.0
PAD_DIAMETER = 30.0
PAD_HEIGHT = 3.0
SLOT_LENGTH = 20.0
SLOT_WIDTH = 6.0
SLOT_OFFSET_X = (PLATE_LENGTH / 2.0) - SLOT_LENGTH / 2.0 - 8.0
HOLE_OFFSET_X = 20.0
HOLE_OFFSET_Y = 15.0
CSK_HOLE_DIA = 4.2
CSK_HEAD_DIA = 8.0
CSK_HEAD_ANGLE = 90.0
BOSS_DIAMETER = 10.0
BOSS_HEIGHT = 2.0
CHAMFER_SIZE = 0.5

plate = s3d.extrude("plate", s3d.ellipse(PLATE_LENGTH, PLATE_WIDTH), PLATE_THICKNESS)
pad = s3d.at(s3d.cylinder("pad", PAD_DIAMETER, PAD_HEIGHT), z=PLATE_THICKNESS)
bosses = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), on=[s3d.Frame((15.0, 10.0, 0.0)), s3d.Frame((-15.0, 10.0, 0.0)), s3d.Frame((0.0, -12.0, 0.0))], z=PLATE_THICKNESS)
s3d.join(plate, pad, bosses)
slot_cut = s3d.extrude("slot cutter", s3d.slot(SLOT_LENGTH, SLOT_WIDTH), 2 * (PLATE_THICKNESS + PAD_HEIGHT), both=True)
slot_cut = s3d.at(slot_cut, z=PLATE_THICKNESS / 2.0)
s3d.cut(plate, s3d.at(s3d.copy(slot_cut), x=-SLOT_OFFSET_X), s3d.at(slot_cut, x=SLOT_OFFSET_X))
s3d.hole(plate, CSK_HOLE_DIA, on=[s3d.Frame((HOLE_OFFSET_X, HOLE_OFFSET_Y, 0.0)), s3d.Frame((HOLE_OFFSET_X, -HOLE_OFFSET_Y, 0.0)), s3d.Frame((-HOLE_OFFSET_X, HOLE_OFFSET_Y, 0.0)), s3d.Frame((-HOLE_OFFSET_X, -HOLE_OFFSET_Y, 0.0))], csk=(CSK_HEAD_DIA, CSK_HEAD_ANGLE))