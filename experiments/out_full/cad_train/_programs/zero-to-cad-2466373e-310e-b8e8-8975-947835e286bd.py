import sand3d as s3d

KNOB_RADIUS = 30.0
KNOB_HEIGHT = 20.0
LOGO_WIDTH = 20.0
LOGO_HEIGHT = 10.0
LOGO_DEPTH = 2.0
COUNTERBORE_DIAMETER = 10.0
COUNTERBORE_DEPTH = 12.0
SIDE_FILLET_RADIUS = 1.5
SLOT_LENGTH = 25.0
SLOT_WIDTH = 4.0
SLOT_DEPTH = 4.0

base = s3d.cylinder("knob", 2 * KNOB_RADIUS, KNOB_HEIGHT)
s3d.soften(base, SIDE_FILLET_RADIUS, angle=20)
logo = s3d.extrude("logo", s3d.rect(LOGO_WIDTH, LOGO_HEIGHT), LOGO_DEPTH)
logo = s3d.at(logo, z=KNOB_HEIGHT)
s3d.hole(logo, LOGO_HEIGHT / 2, depth=LOGO_DEPTH + SIDE_FILLET_RADIUS, on=logo.face("top"))
s3d.join(base, logo)
s3d.hole(base, COUNTERBORE_DIAMETER, depth=COUNTERBORE_DEPTH + SIDE_FILLET_RADIUS, on=base.face("top"))
slot = s3d.extrude("grip slot", s3d.slot(SLOT_LENGTH, SLOT_WIDTH), SLOT_DEPTH + SIDE_FILLET_RADIUS)
slot_frames = [
    s3d.Frame((KNOB_RADIUS, -SLOT_DEPTH / 2, KNOB_HEIGHT / 2), normal=(0, 1, 0), up=(0, 0, 1)),
    s3d.Frame((-KNOB_RADIUS, SLOT_DEPTH / 2, KNOB_HEIGHT / 2), normal=(0, 1, 0), up=(0, 0, 1)),
]
slots = s3d.at(slot, on=slot_frames)
s3d.cut(base, slots)