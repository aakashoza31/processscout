import sand3d as s3d
BRACKET_LENGTH = 80.0
BRACKET_WIDTH = 40.0
MATERIAL_THICKNESS = 5.0
CHANNEL_WIDTH = 20.0
CHANNEL_DEPTH = 10.0
CHANNEL_LEG_HEIGHT = 12.0
RIB_THICKNESS = 4.0
RIB_HEIGHT = 10.0
RIB_SPACING = 15.0
RIB_MARGIN = 10.0
RIB_COUNT = int((BRACKET_LENGTH - 2 * RIB_MARGIN) / RIB_SPACING) + 1
CHAMFER_DISTANCE = 2.0
OVERLAP = 1.0
EMBED = 2.0
base = s3d.extrude("Bracket", s3d.rect(BRACKET_LENGTH, BRACKET_WIDTH), MATERIAL_THICKNESS)
s3d.chamfer(base, CHAMFER_DISTANCE, edges="top")
s3d.pocket(base, s3d.rect(CHANNEL_WIDTH, CHANNEL_LEG_HEIGHT), depth=CHANNEL_DEPTH + MATERIAL_THICKNESS * 0.01)
rib = s3d.extrude("Rib", s3d.rect(RIB_THICKNESS, MATERIAL_THICKNESS), RIB_HEIGHT)
rib_back = s3d.copy(rib)
rib_z = MATERIAL_THICKNESS - EMBED
rib_y = BRACKET_WIDTH / 2 + MATERIAL_THICKNESS / 2 - OVERLAP
front = s3d.at(rib, on=s3d.grid(RIB_COUNT, 1, RIB_SPACING).move(y=-rib_y), z=rib_z)
back = s3d.at(rib_back, on=s3d.grid(RIB_COUNT, 1, RIB_SPACING).move(y=rib_y), z=rib_z)
s3d.join(base, front, back)