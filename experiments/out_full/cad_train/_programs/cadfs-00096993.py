import sand3d as s3d

BASE_RADIUS = 7.5
BASE_DEPTH = 5.0
NOTCH_RADIUS = 1.0
NOTCH_COUNT = 20
NOTCH_CENTER_RADIUS = BASE_RADIUS
HEX_APOTHEM = 4.0
HEX_CUT_DEPTH = 3.5

part = s3d.cylinder("Part", BASE_RADIUS * 2, BASE_DEPTH)
notch_tool = s3d.at(s3d.cylinder("notch cutter", NOTCH_RADIUS * 2, BASE_DEPTH + 2), z=-1)
s3d.cut(part, s3d.at(notch_tool, on=s3d.ring(NOTCH_COUNT, NOTCH_CENTER_RADIUS, start=90)))
hex_profile = s3d.polygon(6, HEX_APOTHEM * 2 / 0.866)
hex_tool = s3d.at(s3d.extrude("hex recess cutter", hex_profile, HEX_CUT_DEPTH), z=BASE_DEPTH - HEX_CUT_DEPTH, rz=-60)
s3d.cut(part, hex_tool)