import sand3d as s3d

BLOCK_WIDTH = 20.0
BLOCK_HEIGHT = 20.0
OVERALL_LENGTH = 60.0
BLOCK_LENGTH = 20.0
CONNECTOR_RADIUS = 5.0
CONNECTOR_LENGTH = OVERALL_LENGTH - 2.0 * BLOCK_LENGTH

left = s3d.at(s3d.box("LeftBlock", BLOCK_LENGTH, BLOCK_WIDTH, BLOCK_HEIGHT), x=-OVERALL_LENGTH / 2.0 + BLOCK_LENGTH / 2.0)
right = s3d.at(s3d.box("RightBlock", BLOCK_LENGTH, BLOCK_WIDTH, BLOCK_HEIGHT), x=OVERALL_LENGTH / 2.0 - BLOCK_LENGTH / 2.0)
connector = s3d.transform(s3d.cylinder("Connector", 2.0 * CONNECTOR_RADIUS, CONNECTOR_LENGTH), ry=90)
connector = s3d.at(connector, x=-CONNECTOR_LENGTH / 2.0, z=BLOCK_HEIGHT / 2.0)
s3d.join(left, connector, right)