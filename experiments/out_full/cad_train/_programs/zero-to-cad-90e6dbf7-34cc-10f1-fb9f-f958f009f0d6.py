import sand3d as s3d
BRACKET_LENGTH = 80
BRACKET_HEIGHT = 40
THICKNESS = 8
RIB_HEIGHT = 6
RIB_WIDTH = 6
RIB_SPACING = 10
SLOT_WIDTH = 20
SLOT_HEIGHT = 6
HOLE_DIAMETER = 6
HOLE_SPACING = 30
HOLE_OFFSET_Y = -BRACKET_HEIGHT / 4
CHAMFER_DISTANCE = 1.5
plate = s3d.at(s3d.box("Bracket", BRACKET_LENGTH, BRACKET_HEIGHT, THICKNESS), z=RIB_HEIGHT)
plate = s3d.pocket(plate, s3d.rect(SLOT_WIDTH, SLOT_HEIGHT), depth=THICKNESS / 2 + CHAMFER_DISTANCE, on=plate.face("top"))
s3d.chamfer(plate, CHAMFER_DISTANCE, edges="top")
rib_frames = [s3d.Frame((-27, 0, 0)), s3d.Frame((-11, 0, 0)), s3d.Frame((5, 0, 0))]
ribs = s3d.at(s3d.extrude("rib", s3d.rect(RIB_WIDTH, BRACKET_HEIGHT), RIB_HEIGHT), on=rib_frames)
s3d.join(plate, ribs)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(3, 1, HOLE_SPACING).move(y=HOLE_OFFSET_Y))