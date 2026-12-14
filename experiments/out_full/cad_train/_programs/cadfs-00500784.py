import sand3d as s3d

HALF_WIDTH = 4
BASE_HALF_DEPTH = 3
BASE_HEIGHT = 8
BRIDGE_HALF_WIDTH = 1.925
BRIDGE_BOTTOM = 2.075
BRIDGE_TOP = 5.925
BRIDGE_DEPTH = 3
END_DEPTH = 2

base = s3d.box("base", 2 * HALF_WIDTH, 2 * BASE_HALF_DEPTH, BASE_HEIGHT)
ends = s3d.box("ends", 2 * HALF_WIDTH, END_DEPTH, BASE_HEIGHT)
ends = s3d.at(ends, y=BASE_HALF_DEPTH + BRIDGE_DEPTH + END_DEPTH / 2)
end_other = s3d.transform(s3d.copy(ends), mirror="y")
connector = s3d.box("connector", 2 * BRIDGE_HALF_WIDTH, BRIDGE_DEPTH, BRIDGE_TOP - BRIDGE_BOTTOM)
connector = s3d.at(connector, y=BASE_HALF_DEPTH + BRIDGE_DEPTH / 2, z=BRIDGE_BOTTOM)
connector_other = s3d.transform(s3d.copy(connector), mirror="y")
s3d.join(base, ends, end_other, connector, connector_other)