import sand3d as s3d

NUT_DIAMETER = 30.0
NUT_THICKNESS = 12.0
SHAFT_RADIUS = 8.0
CONNECTOR_LENGTH = 50.0
SECTION_COUNT = 5
SHAFT_EXTENSION = 20.0

base = s3d.at(s3d.extrude("parametric_connector", s3d.polygon(6, NUT_DIAMETER), NUT_THICKNESS), rz=30)
sections = [
    s3d.at(s3d.polygon(6, NUT_DIAMETER), z=NUT_THICKNESS, rz=30),
    s3d.at(s3d.polygon(6, NUT_DIAMETER * 0.8 + SHAFT_RADIUS * 2.0 * 0.2), z=NUT_THICKNESS + CONNECTOR_LENGTH / SECTION_COUNT, rz=30),
    s3d.at(s3d.polygon(6, NUT_DIAMETER * 0.6 + SHAFT_RADIUS * 2.0 * 0.4), z=NUT_THICKNESS + CONNECTOR_LENGTH * 2.0 / SECTION_COUNT, rz=30),
    s3d.at(s3d.polygon(6, NUT_DIAMETER * 0.4 + SHAFT_RADIUS * 2.0 * 0.6), z=NUT_THICKNESS + CONNECTOR_LENGTH * 3.0 / SECTION_COUNT, rz=30),
    s3d.at(s3d.polygon(6, NUT_DIAMETER * 0.2 + SHAFT_RADIUS * 2.0 * 0.8), z=NUT_THICKNESS + CONNECTOR_LENGTH * 4.0 / SECTION_COUNT, rz=30),
    s3d.at(s3d.circle(SHAFT_RADIUS * 2.0), z=NUT_THICKNESS + CONNECTOR_LENGTH),
]
taper = s3d.loft("transition", *sections)
shaft = s3d.at(s3d.cylinder("shaft", SHAFT_RADIUS * 2.0, SHAFT_EXTENSION), z=NUT_THICKNESS + CONNECTOR_LENGTH)
s3d.join(base, taper, shaft)