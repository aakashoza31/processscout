import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 6.0
FRAME_HEIGHT = 12.0
HEX_OUTER_DIA = 70.0
HEX_INNER_DIA = 58.0
RIM_OUTER_RADIUS = 32.0
RIM_INNER_RADIUS = 28.0
RIM_HEIGHT = 4.0
HOLE_RADIUS = 2.0
HOLE_CIRCLE_RADIUS = 25.0
FILLET_DISTANCE = 0.3
RIB_HEIGHT = 4.0
RIB_THICKNESS = 2.0

base = s3d.box("Base", BASE_LENGTH, BASE_WIDTH, BASE_THICKNESS)
frame = s3d.extrude("Hex frame", s3d.polygon(6, HEX_OUTER_DIA), FRAME_HEIGHT, on=base.face("top"))
s3d.cut(frame, s3d.extrude("Hex opening", s3d.polygon(6, HEX_INNER_DIA), FRAME_HEIGHT, on=base.face("top")))
s3d.chamfer(frame, FILLET_DISTANCE, edges="side", angle=45)
rim = s3d.at(s3d.tube("Rim", 2 * RIM_OUTER_RADIUS, 2 * RIM_INNER_RADIUS, RIM_HEIGHT), z=BASE_THICKNESS + FRAME_HEIGHT)
rib = s3d.at(s3d.box("Rib", BASE_LENGTH * 0.6, RIB_THICKNESS, RIB_HEIGHT), z=BASE_THICKNESS)
s3d.join(base, frame, rib, rim)
s3d.hole(base, 2 * HOLE_RADIUS, depth=BASE_THICKNESS + FRAME_HEIGHT + RIM_HEIGHT + 2 * FILLET_DISTANCE, on=s3d.ring(6, HOLE_CIRCLE_RADIUS))