import sand3d as s3d

COVER_LENGTH = 80.0
COVER_WIDTH = 60.0
COVER_THICKNESS = 6.0
RIB_HEIGHT = 4.0
RIB_THICKNESS = 2.0
VENT_WIDTH = 8.0
VENT_HEIGHT = 6.0
VENT_SPACING_X = 5.0
VENT_SPACING_Y = 5.0
FILLET_RADIUS = 0.8

plate = s3d.box("Cover", COVER_LENGTH, COVER_WIDTH, COVER_THICKNESS)
vent_tool = s3d.box("Vent cutter", VENT_WIDTH, VENT_HEIGHT, COVER_THICKNESS + RIB_HEIGHT + 2.0)
for row, y in enumerate([-24.5, -13.5, -2.5, 8.5, 19.5]):
    x_shift = 6.5 if row % 2 else 0
    frames = s3d.grid(5, 1, VENT_WIDTH + VENT_SPACING_X).move(x=-7.5 + x_shift, y=y)
    s3d.cut(plate, s3d.at(s3d.copy(vent_tool), on=frames, z=-1.0))
s3d.delete(vent_tool)
cap = s3d.box("Raised cap", COVER_LENGTH + 2 * RIB_THICKNESS, COVER_WIDTH + 2 * RIB_THICKNESS, RIB_HEIGHT)
s3d.at(cap, z=COVER_THICKNESS)
s3d.fillet(cap, FILLET_RADIUS, edges="top")
s3d.join(plate, cap)