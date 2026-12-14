import sand3d as s3d

HEX_X = 7.32
HEX_FLAT_X = 3.683
HEX_FLAT_Y = 6.35
FLANGE_RADIUS = 7.62
BORE_RADIUS = 2.9972
NECK_RADIUS = 5.715
END_RADIUS = 6.35
FLANGE_THICKNESS = 1.27
HEX_LENGTH = 8.89
NECK_THICKNESS = 1.27
END_THICKNESS = 1.27
TOTAL_LENGTH = HEX_LENGTH + NECK_THICKNESS + END_THICKNESS

part = s3d.extrude("hex body", s3d.poly([(HEX_FLAT_X, HEX_FLAT_Y), (HEX_X, 0), (HEX_FLAT_X, -HEX_FLAT_Y), (-HEX_FLAT_X, -HEX_FLAT_Y), (-HEX_X, 0), (-HEX_FLAT_X, HEX_FLAT_Y)]), HEX_LENGTH)
flange = s3d.at(s3d.cylinder("front flange", FLANGE_RADIUS * 2, FLANGE_THICKNESS), z=0)
s3d.join(part, flange)
neck = s3d.at(s3d.cylinder("neck", NECK_RADIUS * 2, NECK_THICKNESS), z=HEX_LENGTH)
s3d.join(part, neck)
s3d.hole(part, BORE_RADIUS * 2)
end_ring = s3d.at(s3d.tube("end ring", END_RADIUS * 2, BORE_RADIUS * 2, END_THICKNESS), z=HEX_LENGTH + NECK_THICKNESS)