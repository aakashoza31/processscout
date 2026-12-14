import sand3d as s3d

KNOB_DIAMETER = 60.0
KNOB_HEIGHT = 20.0
WALL_THICKNESS = 2.0
DISH_RADIUS = 25.0
DISH_DEPTH = 5.0
NOTCH_WIDTH = 8.0
NOTCH_HEIGHT = 12.0
CHAMFER_SIZE = 1.0
SLOT_WIDTH = 6.0
SLOT_LENGTH = 12.0
SLOT_DEPTH = 5.0
HOLE_DIA = 3.0
HOLE_SPACING = 15.0
HOLE_ROWS = 2
HOLE_COLS = 2

dish_tool = s3d.cylinder("Dish cutter", 2 * DISH_RADIUS, DISH_DEPTH + 2 * CHAMFER_SIZE)
dish_tool = s3d.at(dish_tool, z=KNOB_HEIGHT - DISH_DEPTH + CHAMFER_SIZE - (DISH_DEPTH + 2 * CHAMFER_SIZE) / 2)
body = s3d.cylinder("Knob", KNOB_DIAMETER, KNOB_HEIGHT)
s3d.cut(body, dish_tool)
slot_tool = s3d.extrude("side slot cutter", s3d.rect(SLOT_WIDTH, SLOT_LENGTH), SLOT_DEPTH + 2 * CHAMFER_SIZE, both=True)
slot_tool = s3d.at(slot_tool, x=KNOB_DIAMETER / 2 - SLOT_DEPTH / 2 + CHAMFER_SIZE / 2, y=0, z=KNOB_HEIGHT / 2, ry=90)
other_slot = s3d.transform(s3d.copy(slot_tool), mirror="x")
s3d.cut(body, slot_tool, other_slot)
s3d.hole(body, HOLE_DIA, on=s3d.grid(HOLE_COLS, HOLE_ROWS, HOLE_SPACING, HOLE_SPACING))
s3d.chamfer(body, CHAMFER_SIZE, edges="top", angle=30)
