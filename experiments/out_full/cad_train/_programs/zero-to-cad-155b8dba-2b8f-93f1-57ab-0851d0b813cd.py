import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 6.0
BASE_FILLET = 1.5
BOTTOM_FILLET = 1.0
FRAME_LENGTH = 70.0
FRAME_WIDTH = 50.0
FRAME_HEIGHT = 8.0
FRAME_WALL_THICKNESS = 4.0
FRAME_FILLET = 2.0
CHAMFER_FILLET = 0.5
RIB_WIDTH = 5.0
RIB_LENGTH = 20.0
RIB_HEIGHT = 4.0
HOLE_DIAMETER = 8.0
FRAME_INNER_LENGTH = FRAME_LENGTH - 2 * FRAME_WALL_THICKNESS
FRAME_INNER_WIDTH = FRAME_WIDTH - 2 * FRAME_WALL_THICKNESS

base = s3d.extrude("base", s3d.rect(BASE_LENGTH, BASE_WIDTH), BASE_THICKNESS)
s3d.fillet(base, BASE_FILLET, edges="all")
frame = s3d.at(s3d.extrude("frame", s3d.rect(FRAME_LENGTH, FRAME_WIDTH), FRAME_HEIGHT), z=BASE_THICKNESS)
s3d.fillet(frame, FRAME_FILLET, edges="all")
s3d.join(base, frame)
cavity = s3d.at(s3d.extrude("frame cavity", s3d.rect(FRAME_INNER_LENGTH, FRAME_INNER_WIDTH), FRAME_HEIGHT + FRAME_FILLET), z=BASE_THICKNESS)
s3d.fillet(cavity, FRAME_FILLET, edges="all")
s3d.cut(base, cavity)

rib_left = s3d.extrude("underside rib", s3d.rect(RIB_WIDTH, RIB_LENGTH), RIB_HEIGHT)
s3d.chamfer(rib_left, CHAMFER_FILLET, edges="all")
rib_left = s3d.at(rib_left, x=-30.0, y=-20.0, z=-RIB_HEIGHT)
rib_right = s3d.copy(rib_left)
rib_right = s3d.at(rib_right, x=30.0, y=-20.0)
s3d.join(base, rib_left, rib_right)
s3d.hole(base, HOLE_DIAMETER, on=[(-20.0, 0.0), (0.0, 0.0), (20.0, 0.0), (-10.0, 12.0), (10.0, 12.0), (-10.0, -12.0), (10.0, -12.0), (-20.0, 12.0), (20.0, -12.0)])