import sand3d as s3d

OUTER_DIAMETER = 100.0
RIM_WIDTH = 10.0
RIM_HEIGHT = 5.0
PLATE_THICKNESS = 5.0
VENT_OVAL_WIDTH = 8.0
VENT_OVAL_HEIGHT = 4.0
VENT_RING_RADIUS = 35.0
VENT_COUNT = 12
CHAMFER_SIZE = 0.5
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_RADIUS = OUTER_DIAMETER / 2 - RIM_WIDTH / 2 - 5.0

plate = s3d.cylinder("vent plate", OUTER_DIAMETER, PLATE_THICKNESS + RIM_HEIGHT)
rim_cutter = s3d.at(s3d.cylinder("rim cavity", OUTER_DIAMETER - 2 * RIM_WIDTH, RIM_HEIGHT + 1), z=PLATE_THICKNESS)
s3d.cut(plate, rim_cutter)
vents = s3d.extrude("vent cutter", s3d.ellipse(VENT_OVAL_WIDTH, VENT_OVAL_HEIGHT), PLATE_THICKNESS + RIM_HEIGHT + 2)
s3d.cut(plate, s3d.at(vents, on=s3d.ring(VENT_COUNT, VENT_RING_RADIUS)))
s3d.hole(plate, MOUNT_HOLE_DIAMETER, on=s3d.ring(4, MOUNT_HOLE_RADIUS, start=45))
s3d.chamfer(plate, CHAMFER_SIZE, edges="top", angle=30)
