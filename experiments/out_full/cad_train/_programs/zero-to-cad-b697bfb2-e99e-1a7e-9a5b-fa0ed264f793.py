import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 5.0
RIB_HEIGHT = 2.0
RIB_WIDTH = 12.0
FRAME_RADIUS = 30.0
FRAME_THICKNESS = 3.0
FRAME_HEIGHT = 8.0
HOLE_RADIUS = 2.0
CHAMFER_DISTANCE = 0.5
EDGE_FILLET = 1.0
BOTTOM_FILLET = 0.5

base = s3d.at(s3d.extrude("base", s3d.rect(BASE_LENGTH, BASE_WIDTH, r=EDGE_FILLET), BASE_THICKNESS), z=RIB_HEIGHT)
rib = s3d.extrude("underside_rib", s3d.rect(BASE_LENGTH, RIB_WIDTH), RIB_HEIGHT)
s3d.chamfer(rib, BOTTOM_FILLET, edges="bottom")
s3d.join(base, rib)
outer = s3d.polygon(5, FRAME_RADIUS / 2)
inner = s3d.polygon(5, (FRAME_RADIUS - FRAME_THICKNESS) / 2)
frame = s3d.extrude("pentagonal_frame", outer, FRAME_HEIGHT, on=s3d.Frame((0, 0, BASE_THICKNESS + RIB_HEIGHT)))
s3d.cut(frame, s3d.extrude("frame_opening", inner, FRAME_HEIGHT, on=s3d.Frame((0, 0, BASE_THICKNESS + RIB_HEIGHT))))
s3d.chamfer(frame, CHAMFER_DISTANCE, edges="side")
s3d.join(base, frame)
s3d.hole(base, HOLE_RADIUS * 2, on=s3d.ring(5, FRAME_RADIUS))