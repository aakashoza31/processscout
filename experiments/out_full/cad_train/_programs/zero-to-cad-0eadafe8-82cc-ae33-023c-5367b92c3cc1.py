import sand3d as s3d

RACK_LENGTH = 80.0
RACK_HEIGHT = 10.0
RACK_THICKNESS = 5.0
TOOTH_PITCH = 5.0
TOOTH_WIDTH = 3.5
TOOTH_HEIGHT = 4.0
BASE_OUTER_RADIUS = 15.0
BASE_INNER_RADIUS = 8.0
BASE_HEIGHT = 15.0
HOLE_DIAMETER = 4.0
CSK_DIAMETER = 6.5
CSK_DEPTH = 2.0
HOLE_SPACING = 30.0
HOLE_COUNT = 2
CHAMFER_LEN = 0.2

rack = s3d.box("rack", RACK_LENGTH, RACK_THICKNESS, RACK_HEIGHT)
s3d.chamfer(rack, CHAMFER_LEN, edges="side", angle=45)

def tooth():
    t = s3d.box("tooth", TOOTH_WIDTH, TOOTH_HEIGHT, RACK_THICKNESS)
    return s3d.chamfer(t, CHAMFER_LEN, edges="side", angle=45)

teeth = s3d.at(tooth(), on=s3d.grid(16, 1, TOOTH_PITCH), z=RACK_HEIGHT)
rack = s3d.join(rack, teeth)
hub = s3d.tube("hub", BASE_OUTER_RADIUS * 2, BASE_INNER_RADIUS * 2, BASE_HEIGHT)
assembly = s3d.join(hub, rack)
s3d.hole(assembly, HOLE_DIAMETER, cbore=(CSK_DIAMETER, CSK_DEPTH), on=s3d.grid(HOLE_COUNT, 1, HOLE_SPACING))