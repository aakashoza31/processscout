import sand3d as s3d

PLATE_LENGTH = 100.0
PLATE_WIDTH = 80.0
PLATE_THICKNESS = 10.0
HOLE_DIA = 6.0
HOLE_MARGIN = 10.0
JOINT_FILLET = 2.0
TUBE_OUTER_DIA = 20.0
TUBE_INNER_DIA = 15.0
TUBE_LENGTH = 60.0
BRACE_HEIGHT = 20.0

plate = s3d.box("plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
s3d.fillet(plate, JOINT_FILLET)
s3d.hole(plate, HOLE_DIA, on=s3d.grid(2, 2, PLATE_LENGTH - 2 * HOLE_MARGIN, PLATE_WIDTH - 2 * HOLE_MARGIN))
tube = s3d.tube("tube", TUBE_OUTER_DIA, TUBE_INNER_DIA, TUBE_LENGTH)
tube = s3d.at(tube, z=PLATE_THICKNESS)
brace = s3d.loft("brace", s3d.at(s3d.circle(TUBE_OUTER_DIA), z=0), s3d.at(s3d.rect(TUBE_OUTER_DIA, TUBE_OUTER_DIA), z=BRACE_HEIGHT))
s3d.join(plate, tube, brace)