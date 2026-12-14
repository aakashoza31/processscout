import sand3d as s3d
OVERALL_LENGTH = 1620.0
OVERALL_WIDTH = 840.0
RAIL_THICKNESS = 25.0
UPRIGHT_HEIGHT = 450.0

def rail(name, w, d, h, x, y, z):
    return s3d.at(s3d.box(name, w, d, h), x=x, y=y, z=z)

half_length = OVERALL_LENGTH / 2
half_width = OVERALL_WIDTH / 2
offset_x = half_length - RAIL_THICKNESS / 2
offset_y = half_width - RAIL_THICKNESS / 2
inner_width = OVERALL_WIDTH - 2 * RAIL_THICKNESS
bottom_z = 0
top_z = RAIL_THICKNESS + UPRIGHT_HEIGHT
parts = [
    rail("bottom_long_a", OVERALL_LENGTH, RAIL_THICKNESS, RAIL_THICKNESS, 0, -offset_y, bottom_z),
    rail("bottom_long_b", OVERALL_LENGTH, RAIL_THICKNESS, RAIL_THICKNESS, 0, offset_y, bottom_z),
    rail("bottom_end_a", RAIL_THICKNESS, inner_width, RAIL_THICKNESS, -offset_x, 0, bottom_z),
    rail("bottom_end_b", RAIL_THICKNESS, inner_width, RAIL_THICKNESS, offset_x, 0, bottom_z),
    s3d.at(s3d.box("upright", RAIL_THICKNESS, RAIL_THICKNESS, UPRIGHT_HEIGHT), on=s3d.grid(2, 2, OVERALL_LENGTH-RAIL_THICKNESS, OVERALL_WIDTH-RAIL_THICKNESS), z=RAIL_THICKNESS),
    rail("top_long_a", OVERALL_LENGTH, RAIL_THICKNESS, RAIL_THICKNESS, 0, -offset_y, top_z),
    rail("top_long_b", OVERALL_LENGTH, RAIL_THICKNESS, RAIL_THICKNESS, 0, offset_y, top_z),
    rail("top_end_a", RAIL_THICKNESS, inner_width, RAIL_THICKNESS, -offset_x, 0, top_z),
    rail("top_end_b", RAIL_THICKNESS, inner_width, RAIL_THICKNESS, offset_x, 0, top_z),
]
frame = parts[0]
s3d.join(frame, *parts[1:])