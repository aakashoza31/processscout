import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 80.0
BASE_THICKNESS = 5.0
FRAME_OUTER_DIAMETER = 60.0
FRAME_INNER_DIAMETER = 40.0
FRAME_HEIGHT = 10.0
FRAME_NOTCH_WIDTH = 8.0
FRAME_NOTCH_LENGTH = 20.0
FILLET_RADIUS = 1.5
CHAMFER_DISTANCE = 0.5
HOLE_DIAMETER = 6.0
HOLE_OFFSET = 20.0

frame = s3d.extrude("Frame", s3d.polygon(6, FRAME_OUTER_DIAMETER), FRAME_HEIGHT)
inner = s3d.extrude("Inner cutter", s3d.polygon(6, FRAME_INNER_DIAMETER), FRAME_HEIGHT)
s3d.cut(frame, inner)
notch = s3d.at(s3d.box("Notch cutter", FRAME_NOTCH_LENGTH, FRAME_NOTCH_WIDTH, FRAME_HEIGHT), y=FRAME_OUTER_DIAMETER / 2 - FRAME_NOTCH_WIDTH / 2)
s3d.cut(frame, notch)
s3d.hole(frame, HOLE_DIAMETER, on=s3d.grid(2, 2, HOLE_OFFSET * 2, HOLE_OFFSET * 2))
s3d.fillet(frame, FILLET_RADIUS, edges="side")
s3d.chamfer(frame, CHAMFER_DISTANCE, edges="top", angle=68)
s3d.at(frame, z=BASE_THICKNESS)