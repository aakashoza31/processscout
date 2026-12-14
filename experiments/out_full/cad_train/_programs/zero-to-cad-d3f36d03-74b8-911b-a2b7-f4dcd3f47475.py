import sand3d as s3d

SQUARE_SIDE = 80.0
THICKNESS = 5.0
CORNER_FILLET = 3.0
VENT_BASE = 12.0
VENT_HEIGHT = 10.0
VENT_SPACING_X = 20.0
VENT_SPACING_Y = 20.0
VENT_ROWS = 3
VENT_COLS = 3
MOUNT_HOLE_DIA = 4.0
MOUNT_HOLE_OFFSET = 10.0
RIB_HEIGHT = 1.5
RIB_THICKNESS = 2.0
RIB_WIDTH_MARGIN = 20.0

plate = s3d.extrude("Plate", s3d.rect(SQUARE_SIDE, SQUARE_SIDE, r=CORNER_FILLET), THICKNESS)
vent_profile = s3d.poly([(0, 0), (VENT_BASE, 0), (VENT_BASE / 2, VENT_HEIGHT)])
vent_frames = [
    s3d.Frame((20, 20, 0)), s3d.Frame((20, 40, 0)), s3d.Frame((20, 60, 0)),
    s3d.Frame((40, 20, 0)), s3d.Frame((40, 40, 0)), s3d.Frame((40, 60, 0)),
    s3d.Frame((60, 20, 0)), s3d.Frame((60, 40, 0)), s3d.Frame((60, 60, 0)),
]
vent_tool = s3d.extrude("Vent cutter", vent_profile, THICKNESS + 0.02)
vent_tool = s3d.at(vent_tool, z=-0.01)
vent_tools = s3d.at(vent_tool, on=vent_frames)
s3d.cut(plate, vent_tools)
s3d.hole(plate, MOUNT_HOLE_DIA, on=[(10, 10), (70, 10), (10, 70), (70, 70)])
rib_width = SQUARE_SIDE - RIB_WIDTH_MARGIN
rib_x = s3d.at(s3d.box("First rib", rib_width, RIB_THICKNESS, RIB_HEIGHT), z=THICKNESS)
rib_y = s3d.at(s3d.box("Second rib", RIB_THICKNESS, rib_width, RIB_HEIGHT), z=THICKNESS + RIB_HEIGHT)
s3d.join(plate, rib_x, rib_y)