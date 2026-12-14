import sand3d as s3d

SHAFT_DIAMETER = 30.0
SHAFT_LENGTH = 60.0
KEYSEAT_WIDTH = 10.0
KEYSEAT_DEPTH = 6.0
GEAR_TOOTH_COUNT = 12
GEAR_TOOTH_WIDTH = 4.0
GEAR_TOOTH_HEIGHT = 5.0
GEAR_TOOTH_OVERLAP = 1.5
BALANCE_HOLE_DIA = 4.0
BALANCE_HOLE_SPACING = 12.0
BALANCE_HOLE_OFFSET = 8.0

shaft = s3d.cylinder("SplitGearShaft", SHAFT_DIAMETER, SHAFT_LENGTH)
keyseat = s3d.box("keyseat cutter", KEYSEAT_WIDTH, KEYSEAT_DEPTH, SHAFT_LENGTH)
keyseat = s3d.at(keyseat, x=SHAFT_DIAMETER / 2 - KEYSEAT_WIDTH / 2, y=SHAFT_DIAMETER / 2 - KEYSEAT_DEPTH / 2)
s3d.cut(shaft, keyseat)

tooth = s3d.box("tooth", GEAR_TOOTH_WIDTH, GEAR_TOOTH_HEIGHT, SHAFT_LENGTH)
tooth = s3d.at(tooth, x=SHAFT_DIAMETER / 2 + GEAR_TOOTH_HEIGHT / 2 - GEAR_TOOTH_OVERLAP)
teeth = s3d.at(tooth, on=s3d.ring(GEAR_TOOTH_COUNT, 0))
s3d.join(shaft, teeth)

num_holes = int((SHAFT_LENGTH - 2 * BALANCE_HOLE_OFFSET) / BALANCE_HOLE_SPACING) + 1
hole_tool = s3d.cylinder("balance hole cutter", BALANCE_HOLE_DIA, SHAFT_LENGTH)
hole_frames = [s3d.Frame((SHAFT_DIAMETER / 2 - BALANCE_HOLE_DIA, 0, BALANCE_HOLE_OFFSET + i * BALANCE_HOLE_SPACING)) for i in range(num_holes)]
hole_tools = s3d.at(hole_tool, on=hole_frames)
s3d.cut(shaft, hole_tools)
