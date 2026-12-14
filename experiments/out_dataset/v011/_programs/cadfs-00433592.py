import sand3d as s3d

BASE_RADIUS = 7.62
BASE_LENGTH = 19.05
HEX_LENGTH = 12.7
HEX_CHAMFER = 1.27
HEX_END_FILLET = 1.27
NOSE_RADIUS = 7.14
NOSE_LENGTH = 12.7
BORE_RADIUS = 6.35
BORE_DEPTH = 25.4

base = s3d.cylinder("base", BASE_RADIUS * 2, BASE_LENGTH)
hex_section = s3d.extrude("hex section", s3d.polygon(6, 17.57), HEX_LENGTH)
s3d.chamfer(hex_section, HEX_CHAMFER, edges="side")
s3d.fillet(hex_section, HEX_END_FILLET, edges="top bottom")
hex_section = s3d.at(hex_section, z=BASE_LENGTH, rz=26.65)
nose = s3d.at(s3d.cylinder("nose", NOSE_RADIUS * 2, NOSE_LENGTH), z=BASE_LENGTH + HEX_LENGTH)
body = s3d.join(base, hex_section, nose)
s3d.hole(body, BORE_RADIUS * 2, depth=BORE_DEPTH, on=body.face("top"))