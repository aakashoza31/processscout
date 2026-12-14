import sand3d as s3d

GUSSET_LENGTH = 60
GUSSET_WIDTH = 60
GUSSET_THICKNESS = 8
CORNER_RADIUS = 5
CHAMFER_DIST = 1
RIB_SPACING = 12
RIB_WIDTH = 3
RIB_HEIGHT = 4
PILOT_HOLE_DIAMETER = 4
PILOT_HOLE_OFFSET = 12

frame = s3d.extrude("Frame", s3d.rect(GUSSET_LENGTH, GUSSET_WIDTH), GUSSET_THICKNESS)
s3d.pocket(frame, s3d.rect(GUSSET_LENGTH - GUSSET_THICKNESS, GUSSET_WIDTH - GUSSET_THICKNESS), depth=GUSSET_THICKNESS)
s3d.chamfer(frame, CHAMFER_DIST)

horizontal_rib = s3d.extrude("Horizontal rib", s3d.rect(RIB_WIDTH, RIB_HEIGHT), GUSSET_THICKNESS)
horizontal_rib = s3d.at(horizontal_rib, x=-2, y=-26)
horizontal_ribs = s3d.at(s3d.copy(horizontal_rib), on=s3d.grid(3, 1, RIB_SPACING))
s3d.join(frame, horizontal_rib, horizontal_ribs)

vertical_rib = s3d.extrude("Vertical rib", s3d.rect(RIB_WIDTH, RIB_HEIGHT), GUSSET_THICKNESS)
vertical_rib = s3d.at(vertical_rib, x=-26, y=-2, rz=90)
vertical_ribs = s3d.at(s3d.copy(vertical_rib), on=s3d.grid(1, 3, 0, RIB_SPACING))
s3d.join(frame, vertical_rib, vertical_ribs)