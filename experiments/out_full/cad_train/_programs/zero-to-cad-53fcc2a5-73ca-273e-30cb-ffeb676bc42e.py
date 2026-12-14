import sand3d as s3d

CHUTE_LENGTH = 80.0
OUTER_RADIUS = 20.0
WALL_THICKNESS = 2.0
INNER_RADIUS = OUTER_RADIUS - WALL_THICKNESS
BOTTOM_FILLET_RADIUS = 10.0
RIB_COUNT = 4
RIB_WIDTH = 4.0
RIB_THICKNESS = 1.0
RIB_HEIGHT = CHUTE_LENGTH - 20.0
RIB_START_OFFSET = 10.0
MOUNT_HOLE_DIA = 10.0
MOUNT_HOLE_DEPTH = 5.0
MOUNT_HOLE_OFFSET = 10.0
CHAMFER_SIZE = 0.5
VENT_COUNT = 3
VENT_WIDTH = 3.0
VENT_HEIGHT = 10.0

body = s3d.cylinder("Chute", OUTER_RADIUS * 2, CHUTE_LENGTH)
s3d.fillet(body, BOTTOM_FILLET_RADIUS, edges="bottom")
cavity = s3d.at(s3d.cylinder("Cavity", INNER_RADIUS * 2, CHUTE_LENGTH - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.fillet(cavity, BOTTOM_FILLET_RADIUS - WALL_THICKNESS, edges="bottom")
s3d.cut(body, cavity)
rib = s3d.box("Rib", RIB_THICKNESS, RIB_WIDTH, RIB_HEIGHT)
ribs = s3d.at(rib, z=RIB_START_OFFSET, on=s3d.ring(RIB_COUNT, INNER_RADIUS - RIB_THICKNESS / 2))
s3d.join(body, ribs)
vent_frames = [s3d.Frame((0, 0, CHUTE_LENGTH * (i + 1) / (VENT_COUNT + 1)), normal=(1, 0, 0)) for i in range(VENT_COUNT)]
s3d.hole(body, VENT_WIDTH, depth=OUTER_RADIUS + WALL_THICKNESS, on=vent_frames)
mount_frame = s3d.Frame((OUTER_RADIUS, 0, CHUTE_LENGTH - MOUNT_HOLE_OFFSET), normal=(1, 0, 0))
s3d.hole(body, MOUNT_HOLE_DIA, depth=WALL_THICKNESS / 2, on=mount_frame)
s3d.chamfer(body, CHAMFER_SIZE, edges="top")