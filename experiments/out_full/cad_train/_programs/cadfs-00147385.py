import sand3d as s3d

OUTER_RADIUS = 38.1
MIDDLE_RADIUS = 25.4
BORE_RADIUS = 12.7
TAB_RADIUS = 3.175
BASE_HEIGHT = 12.7
RAISED_HEIGHT = 19.05
TAB_COUNT = 12

part = s3d.cylinder("Part", OUTER_RADIUS * 2, BASE_HEIGHT)
tabs = s3d.at(s3d.cylinder("PerimeterTabs", TAB_RADIUS * 2, BASE_HEIGHT), on=s3d.ring(TAB_COUNT, OUTER_RADIUS, start=90))
s3d.join(part, tabs)
raised = s3d.cylinder("RaisedRing", MIDDLE_RADIUS * 2, RAISED_HEIGHT)
s3d.join(part, raised)
s3d.hole(part, BORE_RADIUS * 2, depth=RAISED_HEIGHT + BASE_HEIGHT)
