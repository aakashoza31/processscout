import sand3d as s3d

OUTER_HALF_WIDTH = 45.03
OUTER_HALF_HEIGHT = 53.5
INNER_HALF_WIDTH = 33.44
INNER_HALF_HEIGHT = 45.03
EXTRUSION_OFFSET = 25.4
EXTRUSION_DEPTH = 56.642
OPENING_HALF_HEIGHT = 25.6
OPENING_DEPTH = 25.4
HOLE_CENTER_1 = 30.58
HOLE_CENTER_2 = 34.05
HOLE_RADIUS_1 = 10.6
HOLE_RADIUS_2 = 12.33

part = s3d.extrude("Bracket", s3d.rect(2 * OUTER_HALF_WIDTH, 2 * OUTER_HALF_HEIGHT), EXTRUSION_DEPTH)
part = s3d.at(part, z=EXTRUSION_OFFSET)
opening = s3d.extrude("Frame opening", s3d.rect(2 * INNER_HALF_WIDTH, 2 * INNER_HALF_HEIGHT), EXTRUSION_DEPTH + 2)
opening = s3d.at(opening, z=EXTRUSION_OFFSET - 1)
s3d.cut(part, opening)

side_rail_thickness = OUTER_HALF_WIDTH - INNER_HALF_WIDTH
window_center_x = (OUTER_HALF_WIDTH + INNER_HALF_WIDTH) / 2
window = s3d.box("Side opening", side_rail_thickness + 2, 2 * OPENING_HALF_HEIGHT, OPENING_DEPTH)
window = s3d.at(window, x=window_center_x, z=EXTRUSION_OFFSET + (EXTRUSION_DEPTH - OPENING_DEPTH) / 2)
window_pair = s3d.transform(s3d.copy(window), mirror="x")
s3d.cut(part, window, window_pair)

hole_frame_1 = s3d.Frame((HOLE_CENTER_1, 0, EXTRUSION_OFFSET + EXTRUSION_DEPTH / 2), normal=(0, 1, 0), up=(0, 0, 1))
hole_frame_2 = s3d.Frame((HOLE_CENTER_2, 0, EXTRUSION_OFFSET + EXTRUSION_DEPTH / 2), normal=(0, 1, 0), up=(0, 0, 1))
s3d.hole(part, 2 * HOLE_RADIUS_1, on=hole_frame_1)
s3d.hole(part, 2 * HOLE_RADIUS_2, on=hole_frame_2)