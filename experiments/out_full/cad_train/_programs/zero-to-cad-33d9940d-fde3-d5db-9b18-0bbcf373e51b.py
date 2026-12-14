import sand3d as s3d
import math

KNOB_HEIGHT = 30.0
BOTTOM_DIA = 20.0
TOP_DIA = 40.0
WALL_THICKNESS = 2.0
CLEARANCE_DIA = 10.0
TAB_HEIGHT = 8.0
TAB_WIDTH = 10.0
TAB_LENGTH = 5.0
OVERLAP = 0.2

cone_slope = (TOP_DIA / 2 - BOTTOM_DIA / 2) / KNOB_HEIGHT
inner_radial_offset = WALL_THICKNESS * math.sqrt(1 + cone_slope ** 2)
inner_bottom_z = WALL_THICKNESS
inner_top_z = KNOB_HEIGHT - WALL_THICKNESS
inner_bottom_radius = BOTTOM_DIA / 2 + cone_slope * inner_bottom_z - inner_radial_offset
inner_top_radius = BOTTOM_DIA / 2 + cone_slope * inner_top_z - inner_radial_offset
cutter_extra = WALL_THICKNESS + TAB_HEIGHT
cutter_depth = KNOB_HEIGHT + 2 * cutter_extra

body = s3d.cone("Knob", BOTTOM_DIA, KNOB_HEIGHT, d2=TOP_DIA)
inner = s3d.at(s3d.cone("inner cutter", 2 * inner_bottom_radius, inner_top_z - inner_bottom_z, d2=2 * inner_top_radius), z=inner_bottom_z)
s3d.cut(body, inner)
s3d.hole(body, CLEARANCE_DIA)
tab = s3d.at(s3d.box("Tab", TAB_WIDTH, TAB_LENGTH, TAB_HEIGHT), z=KNOB_HEIGHT - OVERLAP)
s3d.join(body, tab)