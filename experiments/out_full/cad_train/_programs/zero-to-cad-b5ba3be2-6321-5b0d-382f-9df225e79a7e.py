import sand3d as s3d

OUTER_DIAMETER = 50.0
WALL_THICKNESS = 2.5
CAP_HEIGHT = 30.0
SKIRT_HEIGHT = 15.0
GASKET_RADIUS = 12.0
GASKET_DEPTH = 2.0
SLOT_WIDTH = 5.0
SLOT_DEPTH = 3.0
SLOT_LENGTH = SKIRT_HEIGHT * 0.8
CHAMFER_SIZE = 0.5
MOUNT_HOLE_RADIUS = 2.0

outer_radius = OUTER_DIAMETER / 2.0
inner_radius = outer_radius - WALL_THICKNESS
slot_center_y = CAP_HEIGHT + SKIRT_HEIGHT / 2.0
part = s3d.revolve("Cap", [(0, 0), (WALL_THICKNESS, 0), (WALL_THICKNESS, CAP_HEIGHT), (outer_radius, CAP_HEIGHT), (outer_radius, CAP_HEIGHT + SKIRT_HEIGHT), (inner_radius, CAP_HEIGHT + SKIRT_HEIGHT), (inner_radius, 0)])
s3d.chamfer(part, CHAMFER_SIZE, angle=45)
s3d.pocket(part, s3d.circle(GASKET_RADIUS * 2), depth=GASKET_DEPTH, on=part.face("top"))
holes = s3d.cylinder("mounting holes", MOUNT_HOLE_RADIUS * 2, SKIRT_HEIGHT + 2.0)
holes = s3d.at(holes, on=s3d.ring(2, outer_radius - WALL_THICKNESS / 2.0).move(z=CAP_HEIGHT + SKIRT_HEIGHT / 2.0), rx=90)
s3d.cut(part, holes)