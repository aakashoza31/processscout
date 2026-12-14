import sand3d as s3d

PROFILE_LENGTH = 80.0
SECTION_HEIGHT = 40.0
FLANGE_WIDTH = 30.0
FLANGE_THICKNESS = 6.0
WEB_THICKNESS = 8.0
RIB_THICKNESS = 4.0
RIB_HEIGHT = SECTION_HEIGHT - 2 * FLANGE_THICKNESS - 2.0
RIB_DEPTH = 5.0
OUTER_FILLET = 0.5
HOLE_DIAMETER = 5.0
HOLE_SPACING = 20.0
HOLE_COUNT = 3
TOP_FILLET = 3.0

half_h = SECTION_HEIGHT / 2
half_f_w = FLANGE_WIDTH / 2
half_w_t = WEB_THICKNESS / 2
profile = [(-half_f_w, half_h), (half_f_w, half_h), (half_w_t, half_h-FLANGE_THICKNESS), (half_w_t, -half_h+FLANGE_THICKNESS), (half_f_w, -half_h), (-half_f_w, -half_h), (-half_w_t, -half_h+FLANGE_THICKNESS), (-half_w_t, half_h-FLANGE_THICKNESS)]
body = s3d.extrude("Profile", s3d.poly(profile), PROFILE_LENGTH, on=s3d.Frame((0, 0, SECTION_HEIGHT/2), normal=(1,0,0), up=(0,0,1)))
s3d.hole(body, HOLE_DIAMETER, on=s3d.Frame((0,0,SECTION_HEIGHT/2), normal=(1,0,0), up=(0,0,1)))
s3d.fillet(body, TOP_FILLET, edges="top")