import sand3d as s3d

COVER_LENGTH_START = 80.0
COVER_LENGTH_END = 40.0
COVER_HEIGHT = 70.0
SEGMENT_HEIGHT = 10.0
WIDTH_START = 60.0
WIDTH_END = 30.0
NOTCH_WIDTH = 5.0
NOTCH_DEPTH = 2.0
VENT_SLOT_WIDTH = 5.0
VENT_SLOT_HEIGHT = 30.0
THROUGH_HOLE_DIAMETER = 12.0
CHAMFER_SIZE = 0.2

NUM_STEPS = COVER_HEIGHT / SEGMENT_HEIGHT

def section(step):
    width = WIDTH_START + (WIDTH_END - WIDTH_START) * step / NUM_STEPS
    length = COVER_LENGTH_START + (COVER_LENGTH_END - COVER_LENGTH_START) * step / NUM_STEPS
    profile = s3d.poly([(-length / 2, -width / 2), (length / 2, -width / 2), (length / 2, width / 2 - NOTCH_DEPTH), (length / 2 - NOTCH_WIDTH, width / 2 - NOTCH_DEPTH), (length / 2 - NOTCH_WIDTH, width / 2), (-length / 2, width / 2)])
    return s3d.at(profile, z=step * SEGMENT_HEIGHT)

cover = s3d.loft("Cover", section(0), section(1), section(2), section(3), section(4), section(5), section(6), section(7))
slot = s3d.at(s3d.box("VentSlot", COVER_LENGTH_END + SEGMENT_HEIGHT, VENT_SLOT_WIDTH, VENT_SLOT_HEIGHT), x=COVER_LENGTH_START / 2 - COVER_LENGTH_END / 2, z=COVER_HEIGHT / 2 - VENT_SLOT_HEIGHT / 2)
s3d.cut(cover, slot)
s3d.hole(cover, THROUGH_HOLE_DIAMETER, on=s3d.Frame((0, 0, COVER_HEIGHT / 2), normal=(0, 1, 0)))
s3d.chamfer(cover, CHAMFER_SIZE)
