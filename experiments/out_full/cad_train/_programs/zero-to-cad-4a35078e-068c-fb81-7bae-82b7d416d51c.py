import sand3d as s3d

RACK_LENGTH = 80.0
RACK_HEIGHT = 30.0
RACK_THICKNESS = 8.0
TOOTH_WIDTH = 6.0
TOOTH_DEPTH = 4.0
TOOTH_PITCH = 12.0
NUM_TEETH = int((RACK_LENGTH - TOOTH_PITCH) // TOOTH_PITCH) + 1
HOLE_DIAMETER = 5.0
HOLE_SPACING = 30.0
HOLE_OFFSET_Y = RACK_HEIGHT / 2 - 10.0
EDGE_CHAMFER = 1.0
RIB_HEIGHT = RACK_THICKNESS * 0.4
RIB_LENGTH = RACK_LENGTH * 0.8
RIB_WIDTH = RACK_THICKNESS * 0.6
CUTTER_CLEARANCE = 0.1
HOLE_CUT_DEPTH = RACK_THICKNESS + CUTTER_CLEARANCE

rack = s3d.extrude("Rack", s3d.rect(RACK_LENGTH, RACK_HEIGHT, chamfer=EDGE_CHAMFER), RACK_THICKNESS)
rib = s3d.at(s3d.extrude("Rib", s3d.rect(RIB_LENGTH, RIB_WIDTH, chamfer=EDGE_CHAMFER), RIB_HEIGHT), z=RACK_THICKNESS)
s3d.join(rack, rib)

groove = s3d.at(s3d.extrude("ToothGroove", s3d.rect(TOOTH_WIDTH, RACK_THICKNESS, chamfer=EDGE_CHAMFER), TOOTH_DEPTH + CUTTER_CLEARANCE), z=RACK_THICKNESS + RIB_HEIGHT - TOOTH_DEPTH)
grooves = s3d.at(s3d.copy(groove), on=s3d.grid(NUM_TEETH, 1, TOOTH_PITCH).move(x=-RACK_LENGTH / 2 + TOOTH_PITCH / 2))
s3d.cut(rack, grooves)
s3d.delete(groove)

hole_tool = s3d.at(s3d.extrude("MountingHole", s3d.rect(HOLE_DIAMETER, HOLE_DIAMETER, chamfer=EDGE_CHAMFER), HOLE_CUT_DEPTH), z=-CUTTER_CLEARANCE)
holes = s3d.at(s3d.copy(hole_tool), on=s3d.grid(2, 1, HOLE_SPACING).move(y=HOLE_OFFSET_Y - RACK_HEIGHT / 2))
s3d.cut(rack, holes)
s3d.delete(hole_tool)