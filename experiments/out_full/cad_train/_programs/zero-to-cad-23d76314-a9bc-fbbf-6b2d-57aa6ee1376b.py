import sand3d as s3d

OUTER_RADIUS = 40.0
INNER_RADIUS = 30.0
RIM_HEIGHT = 8.0
RIM_TAPER = 2.0
TOOTH_HEIGHT = 4.0
TOOTH_WIDTH = 5.0
NUMBER_OF_TEETH = 20
BORE_DIAMETER = 10.0
CHAMFER_DISTANCE = 0.5

rim = s3d.extrude("Gear", s3d.poly([(INNER_RADIUS, 0), (INNER_RADIUS, RIM_HEIGHT - RIM_TAPER), (OUTER_RADIUS, RIM_HEIGHT), (OUTER_RADIUS, 0)]), RIM_HEIGHT)
tooth_tool = s3d.extrude("tooth cutter", s3d.rect(TOOTH_WIDTH, RIM_HEIGHT * 1.2), RIM_HEIGHT + TOOTH_HEIGHT)
tooth_tool = s3d.at(tooth_tool, x=TOOTH_HEIGHT / 2, z=-TOOTH_HEIGHT / 2)
tooth_tools = s3d.at(tooth_tool, on=s3d.ring(NUMBER_OF_TEETH, OUTER_RADIUS - TOOTH_HEIGHT / 2))
s3d.cut(rim, tooth_tools)
s3d.chamfer(rim, CHAMFER_DISTANCE, edges="cut")