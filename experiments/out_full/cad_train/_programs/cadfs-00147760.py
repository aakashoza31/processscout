import sand3d as s3d

OUTER_RADIUS = 3.97
INNER_RADIUS = 2.15
OVERALL_LENGTH = 152.4
HEX_END_LENGTH = 25.4

outer_d = 2 * OUTER_RADIUS
inner_d = 2 * INNER_RADIUS
round_length = OVERALL_LENGTH - HEX_END_LENGTH
round_part = s3d.tube("round shank", outer_d, inner_d, round_length)
hex_end = s3d.tube("hex end", outer_d, inner_d, HEX_END_LENGTH)
s3d.transform(hex_end, z=round_length)
s3d.join(round_part, hex_end)