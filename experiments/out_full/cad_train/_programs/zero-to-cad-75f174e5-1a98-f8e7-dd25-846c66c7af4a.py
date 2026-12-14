import sand3d as s3d

PULLEY_OUTER_DIA = 80.0
PULLEY_WIDTH = 30.0
HUB_DIA = 30.0
HUB_LENGTH = 20.0
SHAFT_DIA = 12.0
KEY_WIDTH = 6.0
KEY_HEIGHT = 4.0
KEY_LENGTH = HUB_LENGTH * 0.9
KEYSEAT_DEPTH = KEY_HEIGHT
SET_SCREW_DIA = 4.0
SET_SCREW_HEAD_DIA = 8.0
SET_SCREW_HEAD_DEPTH = 3.0
CHAMFER_SIZE = 0.5

pulley = s3d.revolve("pulley", [(0, 0), (HUB_DIA / 2, 0), (HUB_DIA / 2, HUB_LENGTH), (PULLEY_OUTER_DIA / 2, HUB_LENGTH), (PULLEY_OUTER_DIA / 2, HUB_LENGTH + PULLEY_WIDTH - CHAMFER_SIZE), (PULLEY_OUTER_DIA / 2 - CHAMFER_SIZE, HUB_LENGTH + PULLEY_WIDTH), (0, HUB_LENGTH + PULLEY_WIDTH)])
pulley = s3d.cut(pulley, s3d.at(s3d.box("keyseat_tool", KEYSEAT_DEPTH, KEY_WIDTH, KEY_LENGTH), x=HUB_DIA / 2 - KEYSEAT_DEPTH / 2))
set_screw_x = PULLEY_OUTER_DIA / 2 - SET_SCREW_HEAD_DIA / 2
screw_tool = s3d.at(s3d.cylinder("set_screw_tool", SET_SCREW_DIA, HUB_LENGTH + PULLEY_WIDTH + CHAMFER_SIZE), x=set_screw_x, z=(PULLEY_WIDTH + HUB_LENGTH) / 2)
pulley = s3d.cut(pulley, screw_tool)
head_tool = s3d.at(s3d.cylinder("counterbore_tool", SET_SCREW_HEAD_DIA, SET_SCREW_HEAD_DEPTH), x=set_screw_x, z=HUB_LENGTH + PULLEY_WIDTH - SET_SCREW_HEAD_DEPTH / 2)
pulley = s3d.cut(pulley, head_tool)