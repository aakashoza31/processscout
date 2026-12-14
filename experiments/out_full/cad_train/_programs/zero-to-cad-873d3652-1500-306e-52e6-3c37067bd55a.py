import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 80.0
BASE_THICKNESS = 5.0
FRAME_OUTER_RADIUS = 30.0
FRAME_INNER_RADIUS = 25.0
FRAME_HEIGHT = 8.0
HOLE_DIAMETER = 4.0
CHAMFER_DISTANCE = 0.5
FILLET_RADIUS_BASE = 1.0
FILLET_RADIUS_FRAME = 1.5
RIB_THICKNESS = 2.0
RIB_WIDTH = 10.0
RIB_LENGTH = 60.0

base = s3d.extrude("Part", s3d.rect(BASE_LENGTH, BASE_WIDTH, r=FILLET_RADIUS_BASE), BASE_THICKNESS)
rib_x = s3d.at(s3d.box("Rib_X", RIB_LENGTH, RIB_THICKNESS, RIB_THICKNESS), z=BASE_THICKNESS)
s3d.join(base, rib_x)
rib_y = s3d.at(s3d.box("Rib_Y", RIB_THICKNESS, RIB_LENGTH, RIB_THICKNESS), z=BASE_THICKNESS + RIB_THICKNESS)
s3d.join(base, rib_y)
frame_bottom = BASE_THICKNESS + 2 * RIB_THICKNESS
outer = s3d.at(s3d.extrude("Frame", s3d.polygon(5, FRAME_OUTER_RADIUS), FRAME_HEIGHT), z=frame_bottom)
s3d.join(base, outer)
inner_cutter = s3d.extrude("Frame interior", s3d.polygon(5, FRAME_INNER_RADIUS), frame_bottom + FRAME_HEIGHT)
s3d.cut(base, inner_cutter)
s3d.hole(base, HOLE_DIAMETER, on=s3d.ring(5, FRAME_OUTER_RADIUS))
s3d.chamfer(base, CHAMFER_DISTANCE, edges="side", angle=45)