import sand3d as s3d
BRACKET_LENGTH = 80
BRACKET_HEIGHT = 40
BRACKET_THICKNESS = 6
RIB_WIDTH = 12
RIB_THICKNESS = 4
RIB_GAP = 2
HOLE_DIAMETER = 5
HOLE_SPACING = 20
EDGE_CHAMFER = 1

base = s3d.extrude("base", s3d.rect(BRACKET_LENGTH, BRACKET_HEIGHT, chamfer=EDGE_CHAMFER), BRACKET_THICKNESS)
rib_rail_width = (RIB_WIDTH - RIB_GAP) / 2
rail = s3d.extrude("rail", s3d.rect(BRACKET_LENGTH, rib_rail_width, chamfer=EDGE_CHAMFER), RIB_THICKNESS)
negative_rail = s3d.at(s3d.copy(rail), y=-(RIB_GAP / 2 + rib_rail_width / 2), z=BRACKET_THICKNESS)
positive_rail = s3d.at(rail, y=RIB_GAP / 2 + rib_rail_width / 2, z=BRACKET_THICKNESS)
s3d.join(base, negative_rail, positive_rail)
hole_frames = s3d.grid(3, 1, HOLE_SPACING).move(y=0, z=BRACKET_THICKNESS / 2).turn(rx=90)
s3d.hole(base, HOLE_DIAMETER, on=hole_frames)
