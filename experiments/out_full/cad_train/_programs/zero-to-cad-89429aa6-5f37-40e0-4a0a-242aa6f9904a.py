import sand3d as s3d

OUTER_RADIUS = 30.0
WALL_THICKNESS = 2.0
CONDUIT_LENGTH = 80.0
SLOT_WIDTH = 5.0
HOLE_DIAMETER = 3.2
CHAMFER_DISTANCE = 0.2
HOLE_OFFSET_Z = 20.0

outer = s3d.cylinder("Conduit", OUTER_RADIUS * 2, CONDUIT_LENGTH)
inner = s3d.at(s3d.cylinder("Interior cutter", (OUTER_RADIUS - WALL_THICKNESS) * 2, CONDUIT_LENGTH), z=WALL_THICKNESS)
s3d.cut(outer, inner)
slot = s3d.at(s3d.box("Slot cutter", SLOT_WIDTH, WALL_THICKNESS, CONDUIT_LENGTH), x=OUTER_RADIUS - SLOT_WIDTH / 2, y=-WALL_THICKNESS * 1.5, z=-CONDUIT_LENGTH / 2)
s3d.cut(outer, slot)
s3d.chamfer(outer, CHAMFER_DISTANCE, angle=1.0)
s3d.hole(outer, HOLE_DIAMETER, on=s3d.Frame((OUTER_RADIUS - WALL_THICKNESS / 2, 0, 0)))