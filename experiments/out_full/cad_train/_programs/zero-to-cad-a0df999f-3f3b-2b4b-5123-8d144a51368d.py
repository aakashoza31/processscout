import sand3d as s3d

FRAME_LENGTH = 100
FRAME_WIDTH = 60
FRAME_THICKNESS = 8
BORDER_THICKNESS = 6
VENT_SLOT_LENGTH = 30
VENT_SLOT_WIDTH = 6
VENT_SLOT_SPACING = 12
HOLE_DIAMETER = 4
HOLE_ROWS = 2
HOLE_COLS = 4
HOLE_MARGIN = 12
CHAMFER_SIZE = 0.8

frame = s3d.extrude("Frame", s3d.rect(FRAME_LENGTH, FRAME_WIDTH), FRAME_THICKNESS)
opening = s3d.extrude("opening", s3d.rect(FRAME_LENGTH - 2 * BORDER_THICKNESS, FRAME_WIDTH - 2 * BORDER_THICKNESS), FRAME_THICKNESS + 2, on=s3d.Frame((0, 0, -1)))
s3d.cut(frame, opening)
vents = s3d.box("vents", VENT_SLOT_LENGTH, FRAME_THICKNESS, VENT_SLOT_WIDTH)
vent_frames = s3d.ring(2, VENT_SLOT_SPACING / 2, start=0, angle=180).move(y=FRAME_WIDTH / 2 - FRAME_THICKNESS / 2)
vents = s3d.at(vents, z=FRAME_THICKNESS / 2 - VENT_SLOT_WIDTH / 2, on=vent_frames)
s3d.cut(frame, vents)
s3d.chamfer(frame, CHAMFER_SIZE)