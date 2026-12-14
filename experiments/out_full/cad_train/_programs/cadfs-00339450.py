import sand3d as s3d

OUTER_WIDTH = 40
INNER_WIDTH = 34
OUTER_DEPTH = 2
INNER_DEPTH = 4

plate = s3d.extrude("outer plate", s3d.rect(OUTER_WIDTH, OUTER_WIDTH), OUTER_DEPTH)
raised = s3d.at(s3d.extrude("inner raised square", s3d.rect(INNER_WIDTH, INNER_WIDTH), INNER_DEPTH - OUTER_DEPTH), z=OUTER_DEPTH)
s3d.join(plate, raised)