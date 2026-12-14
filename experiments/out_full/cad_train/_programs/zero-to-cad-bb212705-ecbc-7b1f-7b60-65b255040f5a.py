import sand3d as s3d

ARM_LENGTH = 80.0
ARM_WIDTH = 30.0
ARM_THICKNESS = 8.0
RIB_WIDTH = 12.0
RIB_HEIGHT = 4.0
VENT_HOLE_RADIUS = 3.0
VENT_HOLE_SPACING_EDGE = 10.0
VENT_HOLE_COUNT = 5
BLIND_HOLE_RADIUS = 2.0
BLIND_HOLE_DEPTH = 5.0
BLIND_GRID_X = 4
BLIND_GRID_Y = 2
GRID_SPACING_X = 15.0
GRID_SPACING_Y = 12.0
CHAMFER_SIZE = 0.5

arm = s3d.box("Pivot arm", ARM_LENGTH, ARM_WIDTH, ARM_THICKNESS)
rib = s3d.at(s3d.box("Raised rib", ARM_LENGTH, RIB_WIDTH, RIB_HEIGHT), z=ARM_THICKNESS)
s3d.join(arm, rib)
vent_frames = s3d.grid(VENT_HOLE_COUNT, 1, (ARM_LENGTH - 2 * VENT_HOLE_SPACING_EDGE) / (VENT_HOLE_COUNT - 1)).move(y=0, z=ARM_THICKNESS / 2)
vent_frames = [frame.turn(rx=90) for frame in vent_frames]
s3d.hole(arm, 2 * VENT_HOLE_RADIUS, depth=ARM_WIDTH + RIB_WIDTH + ARM_THICKNESS, on=vent_frames)
blind_frames = s3d.grid(BLIND_GRID_X, BLIND_GRID_Y, GRID_SPACING_X, GRID_SPACING_Y).move(x=-ARM_LENGTH / 2 + GRID_SPACING_X, y=-ARM_WIDTH / 2 + GRID_SPACING_Y, z=ARM_THICKNESS + RIB_HEIGHT)
s3d.hole(arm, 2 * BLIND_HOLE_RADIUS, depth=BLIND_HOLE_DEPTH, on=blind_frames)
s3d.chamfer(arm, CHAMFER_SIZE, edges="top")