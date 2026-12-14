import sand3d as s3d
OUTER_LEFT = -280
OUTER_RIGHT = 220
OUTER_BOTTOM = -225
OUTER_TOP = 225
INNER_LEFT = -165
INNER_RIGHT = 165
INNER_BOTTOM = -165
INNER_TOP = 165
CROSSBAR_HALF_WIDTH = 22.5
HOLE_RADIUS = 2.75
PLATE_DEPTH = 20
PLATE_OFFSET = 25
CUTTER_MARGIN = 2 * PLATE_DEPTH
plate = s3d.box("Frame", OUTER_RIGHT - OUTER_LEFT, OUTER_TOP - OUTER_BOTTOM, PLATE_DEPTH)
opening_w = INNER_RIGHT - CROSSBAR_HALF_WIDTH
opening_d = INNER_TOP - CROSSBAR_HALF_WIDTH
cutter_h = PLATE_DEPTH + 2 * CUTTER_MARGIN
s3d.cut(plate,
    s3d.at(s3d.box("Opening SW", opening_w, opening_d, cutter_h), x=-63.75, y=-93.75, z=-CUTTER_MARGIN),
    s3d.at(s3d.box("Opening SE", opening_w, opening_d, cutter_h), x=108.75, y=-93.75, z=-CUTTER_MARGIN),
    s3d.at(s3d.box("Opening NW", opening_w, opening_d, cutter_h), x=-63.75, y=93.75, z=-CUTTER_MARGIN),
    s3d.at(s3d.box("Opening NE", opening_w, opening_d, cutter_h), x=108.75, y=93.75, z=-CUTTER_MARGIN))
s3d.hole(plate, HOLE_RADIUS * 2, on=[s3d.Frame((-230, 204, 10)), s3d.Frame((-198, 204, 10)), s3d.Frame((90, 204, 10)), s3d.Frame((122, 204, 10)), s3d.Frame((-230, -182, 10)), s3d.Frame((-198, -182, 10)), s3d.Frame((90, -182, 10)), s3d.Frame((122, -182, 10))])