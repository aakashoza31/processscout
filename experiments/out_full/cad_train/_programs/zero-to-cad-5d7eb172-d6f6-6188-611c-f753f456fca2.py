import sand3d as s3d

PIPE_OUTER_RADIUS = 12.0
PIPE_THICKNESS = 2.0
PIPE_INNER_RADIUS = PIPE_OUTER_RADIUS - PIPE_THICKNESS
ELBOW_CENTER_OFFSET = 30.0
RIB_WIDTH = 4.0
RIB_HEIGHT = 2.0
RIB_LENGTH = 8.0
SENSOR_HOLE_RADIUS = 2.5
SENSOR_HOLE_DEPTH = 3.0
CHAMFER_DISTANCE = 0.5

tube = s3d.extrude("Tube", s3d.circle(PIPE_OUTER_RADIUS * 2), ELBOW_CENTER_OFFSET)
inner = s3d.extrude("Bore", s3d.circle(PIPE_INNER_RADIUS * 2), ELBOW_CENTER_OFFSET)
tube = s3d.cut(tube, inner)
tube = s3d.at(tube, ry=90, x=-ELBOW_CENTER_OFFSET / 2, z=PIPE_OUTER_RADIUS)
rib_offset = PIPE_OUTER_RADIUS + RIB_WIDTH / 2 - 0.2
rib_x = s3d.box("RibX", RIB_LENGTH, RIB_HEIGHT, RIB_WIDTH)
rib_x = s3d.at(rib_x, x=0, y=rib_offset, z=PIPE_OUTER_RADIUS)
rib_y = s3d.box("RibY", RIB_HEIGHT, RIB_LENGTH, RIB_WIDTH)
rib_y = s3d.at(rib_y, x=rib_offset - ELBOW_CENTER_OFFSET / 2, y=ELBOW_CENTER_OFFSET / 2, z=PIPE_OUTER_RADIUS)
tube = s3d.join(tube, rib_x, rib_y)
s3d.hole(tube, SENSOR_HOLE_RADIUS * 2, depth=SENSOR_HOLE_DEPTH, on=(0, 0, PIPE_OUTER_RADIUS * 2))
s3d.chamfer(tube, CHAMFER_DISTANCE, angle=30)