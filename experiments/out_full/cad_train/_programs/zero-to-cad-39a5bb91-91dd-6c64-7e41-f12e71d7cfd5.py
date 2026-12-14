import sand3d as s3d
OUTER_DIAMETER = 80.0
INNER_DIAMETER = 50.0
THICKNESS = 10.0
CENTRAL_DIMPLE_DIAMETER = 15.0
CENTRAL_DIMPLE_DEPTH = 3.0
SLOT_WIDTH = 8.0
SLOT_LENGTH = 20.0
SLOT_CENTER_RADIUS = (INNER_DIAMETER + OUTER_DIAMETER) / 4.0
CHAMFER_SIZE = 0.8
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_RADIUS = INNER_DIAMETER / 2 + 5.0
RIB_WIDTH = 4.0
RIB_HEIGHT = THICKNESS / 2
RIB_SPAN = INNER_DIAMETER - 10.0

ring = s3d.extrude("Ring", s3d.circle(OUTER_DIAMETER), THICKNESS)
s3d.hole(ring, INNER_DIAMETER)
slot = s3d.extrude("slot cutter", s3d.rect(SLOT_WIDTH, SLOT_LENGTH), THICKNESS + 2.0)
slot = s3d.at(slot, z=-1.0)
slot_frames = [s3d.Frame((SLOT_CENTER_RADIUS, 0, 0)), s3d.Frame((-SLOT_CENTER_RADIUS, 0, 0)), s3d.Frame((0, SLOT_CENTER_RADIUS, 0)), s3d.Frame((0, -SLOT_CENTER_RADIUS, 0))]
s3d.cut(ring, s3d.at(slot, on=slot_frames))
s3d.hole(ring, MOUNT_HOLE_DIAMETER, on=s3d.ring(4, MOUNT_HOLE_RADIUS, start=45))
s3d.chamfer(ring, CHAMFER_SIZE, angle=45)

RIB_CONNECTION_LENGTH = INNER_DIAMETER / 2 - RIB_SPAN / 2
CONNECTION_CENTER = RIB_SPAN / 2 + RIB_CONNECTION_LENGTH / 2
BOOLEAN_MARGIN = 1.0
vertical = s3d.extrude("vertical rib", s3d.rect(RIB_WIDTH, RIB_SPAN), RIB_HEIGHT)
horizontal = s3d.extrude("horizontal rib", s3d.rect(RIB_SPAN, RIB_WIDTH), RIB_HEIGHT)
connection = s3d.extrude("rib connection", s3d.rect(RIB_CONNECTION_LENGTH + 2 * BOOLEAN_MARGIN, RIB_WIDTH), RIB_HEIGHT)
connection_y = s3d.transform(s3d.copy(connection), rz=90)
connections_x = s3d.at(connection, on=s3d.grid(2, 1, 2 * CONNECTION_CENTER))
connections_y = s3d.at(connection_y, on=s3d.grid(2, 1, 2 * CONNECTION_CENTER))
ribs = s3d.at([vertical, horizontal, connections_x, connections_y], z=THICKNESS)
s3d.join(ring, ribs)
