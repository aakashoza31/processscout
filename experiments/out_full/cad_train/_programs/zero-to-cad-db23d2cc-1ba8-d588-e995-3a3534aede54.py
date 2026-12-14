import sand3d as s3d

HEX_FLAT_TO_FLAT = 80.0
CAN_HEIGHT = 60.0
WALL_THICKNESS = 3.0
INLET_DIAMETER = 20.0
INLET_DEPTH = 15.0
RIM_CHAMFER = 2.0
INLET_OFFSET_HEIGHT = 20.0

outer_radius = HEX_FLAT_TO_FLAT / 2
inner_radius = (outer_radius * 0.866 - WALL_THICKNESS) / 0.866
body = s3d.extrude("hexagonal can", s3d.polygon(6, 2 * outer_radius), CAN_HEIGHT)
body = s3d.at(body, rz=90)
body = s3d.chamfer(body, RIM_CHAMFER, edges="top")
void = s3d.extrude("enclosed shell void", s3d.polygon(6, 2 * inner_radius), CAN_HEIGHT - 2 * WALL_THICKNESS)
void = s3d.at(void, z=WALL_THICKNESS, rz=90)
body = s3d.cut(body, void)
inlet = s3d.cylinder("side inlet cutter", INLET_DIAMETER, INLET_DEPTH + WALL_THICKNESS)
inlet = s3d.at(inlet, x=(INLET_DEPTH + WALL_THICKNESS) / 2 - WALL_THICKNESS, y=HEX_FLAT_TO_FLAT / 2, z=INLET_OFFSET_HEIGHT, ry=90)
body = s3d.cut(body, inlet)
