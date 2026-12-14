import sand3d as s3d

LEFT_FLANGE_WIDTH = 30.0
WEB_THICKNESS = 4.0
INNER_SPAN = 41.0
RIGHT_FLANGE_WIDTH = 30.0
FLANGE_THICKNESS = 4.0
WEB_HEIGHT = 41.0
SKETCH_ORIGIN_X = -11.73
EXTRUSION_OFFSET = 25.0
EXTRUSION_DEPTH = 100.0

x_left_flange = SKETCH_ORIGIN_X - LEFT_FLANGE_WIDTH
x_left_web = SKETCH_ORIGIN_X
x_right_web = x_left_web + INNER_SPAN
x_right_flange = x_right_web + WEB_THICKNESS
x_outer_right = x_right_flange + RIGHT_FLANGE_WIDTH
x_center = (x_left_flange + x_outer_right) / 2

y_bottom = 0.0
y_flange_top = y_bottom + FLANGE_THICKNESS
y_web_top = y_bottom + WEB_HEIGHT
y_top = y_web_top + FLANGE_THICKNESS

profile = [
    (x_left_flange - x_center, y_bottom),
    (x_left_web - x_center, y_bottom),
    (x_left_web - x_center, y_web_top),
    (x_right_web - x_center, y_web_top),
    (x_right_web - x_center, y_bottom),
    (x_outer_right - x_center, y_bottom),
    (x_outer_right - x_center, y_flange_top),
    (x_right_flange - x_center, y_flange_top),
    (x_right_flange - x_center, y_top),
    (x_left_web - WEB_THICKNESS - x_center, y_top),
    (x_left_web - WEB_THICKNESS - x_center, y_flange_top),
    (x_left_flange - x_center, y_flange_top),
]
section = s3d.extrude("ExtrudedProfile", s3d.poly(profile), EXTRUSION_DEPTH)
s3d.at(section, z=0)