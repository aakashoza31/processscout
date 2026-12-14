import sand3d as s3d

BRACKET_LENGTH = 80.0
BRACKET_WIDTH = 40.0
BRACKET_THICKNESS = 6.0
RIB_HEIGHT = 12.0
RIB_THICKNESS = 3.0
RIB_SPACING = 15.0
RIB_MARGIN = 4.0
SLOT_WIDTH = 10.0
SLOT_HEIGHT = 20.0
SLOT_OFFSET = 12.0
CHAMFER_SIZE = 0.5
BOLT_HOLE_RADIUS = 2.0

plate = s3d.extrude("Bracket", s3d.rect(BRACKET_LENGTH, BRACKET_WIDTH), BRACKET_THICKNESS)
slot_x = -BRACKET_LENGTH / 2 + SLOT_OFFSET + SLOT_WIDTH / 2
s3d.pocket(plate, s3d.rect(SLOT_WIDTH, SLOT_HEIGHT), depth=BRACKET_THICKNESS, on=s3d.Frame((slot_x, 0, BRACKET_THICKNESS)))
s3d.chamfer(plate, CHAMFER_SIZE)

rib_span = BRACKET_WIDTH - 2 * RIB_MARGIN
rib_count = int((BRACKET_LENGTH - 2 * RIB_MARGIN) / RIB_SPACING) + 1
rib_taper = -1.4321
ribs = s3d.extrude("ribs", s3d.rect(RIB_THICKNESS, rib_span), RIB_HEIGHT, taper=rib_taper)
rib_frames = s3d.grid(rib_count, 1, RIB_SPACING).move(x=RIB_MARGIN / 2 - RIB_SPACING / 2, z=BRACKET_THICKNESS - BRACKET_THICKNESS / 600)
ribs = s3d.at(ribs, on=rib_frames)
s3d.join(plate, ribs)
