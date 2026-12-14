import sand3d as s3d

CHANNEL_LENGTH = 90.0
CHANNEL_HEIGHT = 40.0
WEB_THICKNESS = 5.0
FLANGE_WIDTH = 20.0
FLANGE_THICKNESS = 8.0
RIB_THICKNESS = 4.0
RIB_HEIGHT = 6.0
RIB_COUNT = 2
CHAMFER_SIZE = 1.0
HOLE_DIAMETER = 5.0
HOLE_OFFSET_FROM_END = 10.0

half_web = WEB_THICKNESS / 2
half_height = CHANNEL_HEIGHT / 2
flange_outer_x = half_web + FLANGE_WIDTH
x_shift = (WEB_THICKNESS + 2 * FLANGE_WIDTH) / 2
web = s3d.at(s3d.box("Web", WEB_THICKNESS, CHANNEL_HEIGHT, CHANNEL_LENGTH), x=-x_shift)
top_flange = s3d.extrude("TopFlange", s3d.poly([
    (half_web - x_shift, half_height - FLANGE_THICKNESS),
    (flange_outer_x - x_shift, half_height - FLANGE_THICKNESS + CHAMFER_SIZE),
    (flange_outer_x - x_shift, half_height - CHAMFER_SIZE),
    (flange_outer_x - CHAMFER_SIZE - x_shift, half_height),
    (half_web - x_shift, half_height),
]), CHANNEL_LENGTH)
bottom_flange = s3d.extrude("BottomFlange", s3d.poly([
    (half_web - x_shift, -half_height),
    (flange_outer_x - CHAMFER_SIZE - x_shift, -half_height),
    (flange_outer_x - x_shift, -half_height + CHAMFER_SIZE),
    (flange_outer_x - x_shift, -half_height + FLANGE_THICKNESS - CHAMFER_SIZE),
    (flange_outer_x - CHAMFER_SIZE - x_shift, -half_height + FLANGE_THICKNESS),
    (half_web - x_shift, -half_height + FLANGE_THICKNESS),
]), CHANNEL_LENGTH)
s3d.join(web, top_flange, bottom_flange)
rib_profile_width = FLANGE_WIDTH - WEB_THICKNESS
rib_x = WEB_THICKNESS + rib_profile_width / 2 - x_shift
rib_y = half_height - FLANGE_THICKNESS / 2 - RIB_HEIGHT / 2
ribs = s3d.at(s3d.box("Rib", rib_profile_width, RIB_HEIGHT, CHANNEL_LENGTH), on=s3d.grid(1, RIB_COUNT, 0, 2 * rib_y), x=rib_x, z=CHANNEL_LENGTH / 2)
s3d.join(web, ribs)
frames = [s3d.Frame((0, half_height, HOLE_OFFSET_FROM_END), normal=(1, 0, 0), up=(0, 1, 0)), s3d.Frame((0, half_height, CHANNEL_LENGTH - HOLE_OFFSET_FROM_END), normal=(1, 0, 0), up=(0, 1, 0))]
s3d.hole(web, HOLE_DIAMETER, on=frames)
