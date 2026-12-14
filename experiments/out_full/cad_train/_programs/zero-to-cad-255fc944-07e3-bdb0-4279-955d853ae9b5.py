import sand3d as s3d
LID_LENGTH = 80
LID_WIDTH = 60
LID_THICKNESS = 5
WALL_THICKNESS = 2
RIB_HEIGHT = 3
RIB_WIDTH = 2
RIB_SPACING = 8
VENT_HOLE_DIAMETER = 4
TONGUE_WIDTH = 15
TONGUE_HEIGHT = 8
TONGUE_THICKNESS = 2
TONGUE_FLEX_WIDTH = 2
CHAMFER_DIST = 0.5
OVERLAP = 0.5

base = s3d.extrude("base", s3d.rect(LID_LENGTH, LID_WIDTH, chamfer=CHAMFER_DIST), LID_THICKNESS)
rib_frames = s3d.grid(8, 1, RIB_SPACING).move(x=2)
ribs = s3d.at(s3d.extrude("rib", s3d.rect(RIB_WIDTH, RIB_HEIGHT, chamfer=CHAMFER_DIST), RIB_HEIGHT + OVERLAP), on=rib_frames, z=LID_THICKNESS - OVERLAP)
s3d.join(base, ribs)
s3d.hole(base, VENT_HOLE_DIAMETER, on=rib_frames)
tongue_x = LID_LENGTH / 2 - TONGUE_THICKNESS / 2
tongue = s3d.at(s3d.extrude("tongue", s3d.rect(TONGUE_WIDTH, TONGUE_HEIGHT, chamfer=CHAMFER_DIST), TONGUE_THICKNESS + OVERLAP), x=tongue_x, z=LID_THICKNESS - OVERLAP)
flex = s3d.at(s3d.box("flex cut", TONGUE_WIDTH - 2 * TONGUE_FLEX_WIDTH, TONGUE_THICKNESS + OVERLAP, TONGUE_THICKNESS + OVERLAP), x=tongue_x, y=TONGUE_HEIGHT / 2 - (TONGUE_THICKNESS + OVERLAP) / 2, z=LID_THICKNESS - OVERLAP)
s3d.cut(tongue, flex)
s3d.join(base, tongue)