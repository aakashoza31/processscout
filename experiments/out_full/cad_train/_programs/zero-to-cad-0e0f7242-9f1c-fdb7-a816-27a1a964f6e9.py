import sand3d as s3d
OUTER_DIAMETER = 80.0
WALL_THICKNESS = 4.0
HOUSING_LENGTH = 30.0
INLET_PORT_WIDTH = 30.0
INLET_PORT_HEIGHT = 20.0
INLET_PORT_DEPTH = 5.0
CHAMFER_DISTANCE = 1.0
SLOT_WIDTH = 5.0
SLOT_LENGTH = 12.0
SLOT_DEPTH = WALL_THICKNESS + 0.5
SLOT_MARGIN = 8.0
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_SPACING = 30.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 4.0
RIB_COUNT = 3
outer_radius = OUTER_DIAMETER / 2
inner_radius = outer_radius - WALL_THICKNESS
body = s3d.cylinder("Housing", OUTER_DIAMETER, HOUSING_LENGTH)
s3d.chamfer(body, CHAMFER_DISTANCE, edges="top", angle=30)
cavity = s3d.at(s3d.cylinder("Cavity", inner_radius * 2, HOUSING_LENGTH - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(body, cavity)
inlet = s3d.at(s3d.box("Inlet cutter", INLET_PORT_WIDTH, INLET_PORT_DEPTH + 0.1, INLET_PORT_HEIGHT), y=-OUTER_DIAMETER / 2 + INLET_PORT_DEPTH / 2, z=(HOUSING_LENGTH-INLET_PORT_HEIGHT)/2)
s3d.cut(body, inlet)
slot_tool = s3d.at(s3d.extrude("Vent slot", s3d.rect(SLOT_WIDTH, SLOT_LENGTH), SLOT_DEPTH + 0.1), z=HOUSING_LENGTH-SLOT_DEPTH)
slots = s3d.at(slot_tool, on=s3d.ring(4, OUTER_DIAMETER/2-SLOT_MARGIN))
s3d.cut(body, slots)
s3d.hole(body, MOUNT_HOLE_DIAMETER, on=[(0, 0), (MOUNT_HOLE_SPACING/2, MOUNT_HOLE_SPACING*0.866), (-MOUNT_HOLE_SPACING/2, MOUNT_HOLE_SPACING*0.866)])
rib = s3d.box("Internal rib", RIB_WIDTH, RIB_HEIGHT, WALL_THICKNESS)
ribs = [s3d.at(s3d.copy(rib), x=inner_radius-RIB_WIDTH/2, z=(i+1)*HOUSING_LENGTH/(RIB_COUNT+1)) for i in range(RIB_COUNT)]
s3d.join(body, ribs)