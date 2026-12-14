import sand3d as s3d
OVERALL_DIAMETER = 80.0
THICKNESS = 5.0
HOLE_DIAMETER = 30.0
RIB_WIDTH = 5.0
RIB_HEIGHT = 3.0
CHAMFER_SIZE = 1.0
KNURL_PITCH = 4.0
KNURL_DEPTH = 0.5
MAX_RADIUS = (OVERALL_DIAMETER / 2 - RIB_WIDTH) - KNURL_PITCH
KNURL_WIDTH = KNURL_PITCH * 0.8
base = s3d.cylinder("base", OVERALL_DIAMETER, THICKNESS)
s3d.hole(base, HOLE_DIAMETER)
rim = s3d.tube("rim", OVERALL_DIAMETER, OVERALL_DIAMETER - 2 * RIB_WIDTH, RIB_HEIGHT)
s3d.at(rim, z=THICKNESS)
s3d.join(base, rim)
knurl = s3d.box("knurl", KNURL_WIDTH, KNURL_WIDTH, KNURL_DEPTH)
s3d.chamfer(knurl, CHAMFER_SIZE, edges="side", angle=45)
knurls = s3d.at(knurl, on=s3d.grid(19, 19, KNURL_PITCH, KNURL_PITCH).move(x=-36, y=-36), z=THICKNESS)
knurl_field = s3d.merge(*knurls)
band = s3d.tube("band", MAX_RADIUS * 2, HOLE_DIAMETER + 2 * KNURL_PITCH, KNURL_DEPTH)
s3d.at(band, z=THICKNESS)
s3d.intersect(knurl_field, band)
s3d.join(base, knurl_field)
