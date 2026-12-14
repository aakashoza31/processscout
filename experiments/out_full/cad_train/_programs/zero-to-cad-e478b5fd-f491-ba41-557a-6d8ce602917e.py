import sand3d as s3d
import math
GEAR_OUTER_DIAMETER = 80.0
GEAR_THICKNESS = 15.0
BEVEL_TAPER_ANGLE = 12.0
HUB_DIAMETER = 30.0
BORE_DIAMETER = 10.0
NUM_TEETH = 20
TOOTH_WIDTH = 5.0
TOOTH_DEPTH = 4.0
GROOVE_WIDTH = 3.0
GROOVE_DEPTH = 2.0
NUM_GROOVE_CUTS = 12

top_radius = GEAR_OUTER_DIAMETER / 2 - GEAR_THICKNESS * math.tan(math.radians(BEVEL_TAPER_ANGLE))
base = s3d.extrude("gear", s3d.circle(GEAR_OUTER_DIAMETER), GEAR_THICKNESS, taper=BEVEL_TAPER_ANGLE)
s3d.hole(base, BORE_DIAMETER)
tooth_radius = GEAR_OUTER_DIAMETER / 2 - TOOTH_DEPTH / 2
groove_radius = GEAR_OUTER_DIAMETER / 2 - GROOVE_DEPTH / 2 - 1.0
tooth_tool = s3d.at(s3d.box("tooth slot", TOOTH_WIDTH, TOOTH_DEPTH, GEAR_THICKNESS + 1), z=-0.5)
tooth_tools = s3d.at(tooth_tool, on=s3d.ring(NUM_TEETH, tooth_radius))
s3d.cut(base, tooth_tools)
groove_tool = s3d.at(s3d.box("groove slot", GROOVE_WIDTH, GROOVE_DEPTH, GEAR_THICKNESS + 1), z=-0.5)
groove_tools = s3d.at(groove_tool, on=s3d.ring(NUM_GROOVE_CUTS, groove_radius))
s3d.cut(base, groove_tools)