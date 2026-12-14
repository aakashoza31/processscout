import sand3d as s3d

FRAME_LENGTH = 80.0
FRAME_WIDTH = 30.0
FRAME_THICKNESS = 5.0
FLANGE_LENGTH = 40.0
FLANGE_WIDTH = 12.0
FLANGE_THICKNESS = 8.0
HOLE_DIAMETER = 6.0
HOLE_SPACING = 40.0
FILLET_RADIUS = 4.0
CHAMFER_DISTANCE = 0.8

frame = s3d.extrude("frame", s3d.rect(FRAME_LENGTH, FRAME_WIDTH), FRAME_THICKNESS)
s3d.cut(frame, s3d.at(s3d.extrude("opening", s3d.rect(FRAME_LENGTH - 10.0, FRAME_WIDTH - 6.0), FRAME_THICKNESS * 2), z=-FRAME_THICKNESS / 2))
flange = s3d.at(s3d.extrude("flange", s3d.rect(FLANGE_LENGTH, FLANGE_WIDTH), FLANGE_THICKNESS), y=FRAME_WIDTH / 2 + FLANGE_WIDTH / 2)
s3d.join(frame, flange)
s3d.fillet(frame, FILLET_RADIUS, edges="all")
s3d.chamfer(frame, CHAMFER_DISTANCE, edges="all")