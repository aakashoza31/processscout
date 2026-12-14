import sand3d as s3d

RUNG_LENGTH = 80.0
RUNG_WIDTH = 30.0
RUNG_THICKNESS = 5.0
RIB_HEIGHT = 4.0
RIB_THICKNESS = 2.0
RIB_OFFSET = 10.0
RIB_INSET = 1.0
HOLE_DIAMETER = 5.0
HOLE_SPACING = 50.0
CHAMFER_SIZE = 0.8
SLOT_DEPTH = 2.0
SLOT_HEIGHT = RUNG_WIDTH * 0.6

rung = s3d.box("ParametricRung", RUNG_LENGTH, RUNG_WIDTH, RUNG_THICKNESS)
slot_tool = s3d.extrude("slot tool", s3d.rect(SLOT_DEPTH, SLOT_HEIGHT), RUNG_THICKNESS)
slot_tools = s3d.at(slot_tool, on=s3d.grid(2, 1, RUNG_LENGTH - 20.0))
s3d.cut(rung, slot_tools)
s3d.hole(rung, HOLE_DIAMETER, on=s3d.grid(2, 1, HOLE_SPACING))
rib_x = -RUNG_LENGTH / 2 + RIB_OFFSET
rib_y_min = -RUNG_WIDTH / 2 + RIB_INSET
rib_y_max = RUNG_WIDTH / 2 - RIB_INSET
rib_y_inner_min = rib_y_min + RIB_HEIGHT
rib_y_inner_max = rib_y_max - RIB_HEIGHT
rib_profile = s3d.poly([(rib_x, rib_y_min), (rib_x + RIB_THICKNESS, rib_y_min), (rib_x + RIB_THICKNESS, rib_y_inner_min), (rib_x + 2 * RIB_THICKNESS, rib_y_inner_min), (rib_x + 2 * RIB_THICKNESS, rib_y_inner_max), (rib_x + RIB_THICKNESS, rib_y_inner_max), (rib_x + RIB_THICKNESS, rib_y_max), (rib_x, rib_y_max)])
rib = s3d.extrude("rib", rib_profile, RIB_HEIGHT, on=rung.face("top"))
s3d.join(rung, rib)
s3d.chamfer(rung, CHAMFER_SIZE, angle=45)