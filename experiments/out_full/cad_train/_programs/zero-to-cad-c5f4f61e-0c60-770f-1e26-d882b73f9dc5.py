import sand3d as s3d

TROUGH_LENGTH = 80.0
TROUGH_WIDTH = 50.0
TROUGH_HEIGHT = 30.0
WALL_THICKNESS = 2.0
BOTTOM_THICKNESS = WALL_THICKNESS
RIB_THICKNESS = 3.0
RIB_SPACING = 12.0
RIB_HEIGHT = 10.0
VENT_SLOT_WIDTH = 5.0
VENT_SLOT_HEIGHT = 8.0
VENT_ROWS = 3
VENT_COLUMNS = 4
VENT_SPACING_X = 10.0
VENT_SPACING_Y = 12.0
CHAMFER_SIZE = 1.5

trough = s3d.extrude("trough", s3d.rect(TROUGH_LENGTH, TROUGH_WIDTH, chamfer=CHAMFER_SIZE), TROUGH_HEIGHT)
cavity = s3d.at(s3d.extrude("cavity", s3d.rect(TROUGH_LENGTH - 2 * WALL_THICKNESS, TROUGH_WIDTH - 2 * WALL_THICKNESS), TROUGH_HEIGHT - BOTTOM_THICKNESS), z=BOTTOM_THICKNESS)
s3d.cut(trough, cavity)
rib_count = int((TROUGH_LENGTH - 2 * WALL_THICKNESS) // RIB_SPACING)
ribs = s3d.at(s3d.box("rib", RIB_THICKNESS, TROUGH_WIDTH - 2 * WALL_THICKNESS, RIB_HEIGHT), on=s3d.grid(rib_count, 1, RIB_SPACING), z=BOTTOM_THICKNESS)
s3d.join(trough, ribs)
vents = s3d.box("vent cutter", WALL_THICKNESS * 2, VENT_SLOT_WIDTH, VENT_SLOT_HEIGHT)
vent_frames = s3d.grid(VENT_ROWS, VENT_COLUMNS, VENT_SPACING_Y, VENT_SPACING_X)
vent_frames = [frame.move(x=TROUGH_LENGTH / 2 - WALL_THICKNESS / 2, y=0, z=TROUGH_HEIGHT / 2 - (VENT_COLUMNS - 1) * VENT_SPACING_X / 2) for frame in vent_frames]
vents = s3d.at(vents, on=vent_frames)
s3d.cut(trough, vents)