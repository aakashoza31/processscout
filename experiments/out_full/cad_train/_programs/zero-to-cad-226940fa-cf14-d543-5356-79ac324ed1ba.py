import sand3d as s3d

CLAMP_LENGTH = 80.0
CLAMP_WIDTH = 30.0
BAND_THICKNESS = 8.0
WALL_THICKNESS = 3.0
SLIT_WIDTH = 4.0
BOLT_HOLE_DIAMETER = 6.0
BOLT_HEAD_DIAMETER = 12.0
BOLT_HEAD_HEIGHT = 4.0
RIB_HEIGHT = 4.0
RIB_WIDTH = 6.0
CHAMFER_SIZE = 0.2

inner_length = CLAMP_LENGTH - 2 * WALL_THICKNESS
inner_width = CLAMP_WIDTH - 2 * WALL_THICKNESS
rib_center_y = -(CLAMP_WIDTH / 2 - WALL_THICKNESS - RIB_HEIGHT / 2)

outer_profile = s3d.rect(CLAMP_LENGTH, CLAMP_WIDTH, chamfer=CHAMFER_SIZE)
clamp = s3d.extrude("Clamp", outer_profile, BAND_THICKNESS)
s3d.cut(clamp, s3d.extrude("Inner opening", s3d.rect(inner_length, inner_width, chamfer=CHAMFER_SIZE), BAND_THICKNESS + 2, z=0) if False else s3d.at(s3d.extrude("Inner opening", s3d.rect(inner_length, inner_width, chamfer=CHAMFER_SIZE), BAND_THICKNESS + 2), z=-1))
rib = s3d.at(s3d.box("Inner rib", RIB_WIDTH, RIB_HEIGHT, BAND_THICKNESS), y=rib_center_y)
s3d.join(clamp, rib)