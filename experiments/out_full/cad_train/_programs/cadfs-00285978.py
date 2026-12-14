import sand3d as s3d
OVERALL_WIDTH = 780
OVERALL_HEIGHT = 1050
BASE_DEPTH = 5
OUTER_BORDER = 3
OUTER_DEPTH = 30
INNER_FRAME_WIDTH = 10
INNER_FRAME_DEPTH = 20

plate = s3d.box("plate", OVERALL_WIDTH, OVERALL_HEIGHT, BASE_DEPTH)
outer = s3d.box("outer frame", OVERALL_WIDTH - 2 * OUTER_BORDER, OVERALL_HEIGHT - 2 * OUTER_BORDER, OUTER_DEPTH)
inner_width = OVERALL_WIDTH - 2 * OUTER_BORDER
inner_height = OVERALL_HEIGHT - 2 * OUTER_BORDER
outer_opening = s3d.box("outer opening", inner_width - 2 * OUTER_BORDER, inner_height - 2 * OUTER_BORDER, OUTER_DEPTH)
s3d.at(outer_opening, z=0)
s3d.cut(outer, outer_opening)
s3d.join(plate, outer)

raised_width = inner_width
raised_height = inner_height
raised = s3d.box("raised frame", raised_width, raised_height, INNER_FRAME_DEPTH)
opening = s3d.box("raised opening", raised_width - 2 * INNER_FRAME_WIDTH, raised_height - 2 * INNER_FRAME_WIDTH, INNER_FRAME_DEPTH)
s3d.at(raised, z=BASE_DEPTH)
s3d.at(opening, z=BASE_DEPTH)
s3d.cut(raised, opening)
s3d.join(plate, raised)