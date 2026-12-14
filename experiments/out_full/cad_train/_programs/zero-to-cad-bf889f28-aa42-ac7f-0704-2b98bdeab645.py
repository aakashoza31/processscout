import sand3d as s3d
BODY_RADIUS = 30.0
BODY_LENGTH = 50.0
INLET_RADIUS = 15.0
INLET_LENGTH = 20.0
WALL_THICKNESS = 5.0
BLIND_BORE_DIAMETER = 10.0
BLIND_BORE_DEPTH = 15.0
RIM_CHAMFER = 2.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_SPACING = 40.0
MOUNT_HOLE_OFFSET = 10.0
SLOT_WIDTH = 8.0
SLOT_HEIGHT = 12.0
RIB_THICKNESS = 4.0
RIB_WIDTH = 20.0
RIB_HEIGHT = 10.0

body = s3d.revolve("valve_body", [(0, 0), (BODY_RADIUS + WALL_THICKNESS, 0), (BODY_RADIUS + WALL_THICKNESS, BODY_LENGTH), (INLET_RADIUS + WALL_THICKNESS, BODY_LENGTH), (INLET_RADIUS + WALL_THICKNESS, BODY_LENGTH + INLET_LENGTH - RIM_CHAMFER), (INLET_RADIUS + WALL_THICKNESS - RIM_CHAMFER, BODY_LENGTH + INLET_LENGTH), (0, BODY_LENGTH + INLET_LENGTH)])
body = s3d.transform(body, rx=-90, y=-(BODY_LENGTH + INLET_LENGTH) / 2, z=BODY_RADIUS + WALL_THICKNESS)
bore_frame = s3d.Frame((0, (BODY_LENGTH + INLET_LENGTH) / 2, BODY_RADIUS + WALL_THICKNESS), normal=(0, -1, 0))
bore = s3d.extrude("bore_tool", s3d.circle(BLIND_BORE_DIAMETER), BLIND_BORE_DEPTH - RIM_CHAMFER, on=bore_frame)
body = s3d.cut(body, bore)
mouth = s3d.extrude("bore_mouth_tool", s3d.circle(BLIND_BORE_DIAMETER + 2 * RIM_CHAMFER), RIM_CHAMFER, taper=45, on=bore_frame)
body = s3d.cut(body, mouth)
slot = s3d.extrude("slot_tool", s3d.rect(SLOT_WIDTH, SLOT_HEIGHT), WALL_THICKNESS * 2, on=s3d.Frame((BODY_RADIUS + WALL_THICKNESS - WALL_THICKNESS, -10, BODY_RADIUS + WALL_THICKNESS), normal=(1, 0, 0)))
body = s3d.cut(body, slot)
mount_tools = s3d.at(s3d.cylinder("mount_tool", MOUNT_HOLE_DIAMETER, WALL_THICKNESS * 2), on=[s3d.Frame((BODY_RADIUS + WALL_THICKNESS - WALL_THICKNESS / 2, -15, BODY_RADIUS + WALL_THICKNESS), normal=(0, 1, 0)), s3d.Frame((BODY_RADIUS + WALL_THICKNESS - WALL_THICKNESS / 2, 25, BODY_RADIUS + WALL_THICKNESS), normal=(0, 1, 0))])
body = s3d.cut(body, mount_tools)
rib = s3d.extrude("internal_rib", s3d.rect(RIB_WIDTH, RIB_HEIGHT), RIB_THICKNESS, on=s3d.Frame((0, -10, BODY_RADIUS + 2 * WALL_THICKNESS), normal=(0, 0, 1)))
body = s3d.join(body, rib)